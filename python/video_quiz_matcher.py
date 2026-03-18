import os
import re
import json
import time
import warnings
import pandas as pd
import numpy as np
from pathlib import Path
from xml.etree.ElementTree import ParseError

warnings.filterwarnings("ignore")

# ─────────────────────────────────────────────
# CONFIG — edit these
# ─────────────────────────────────────────────
LINKS_FILE      = r"D:\City College Dropbox\Melanie Victoria Adler\Personal\Education_Grant\PhysicsMaterial\Fall2024experimentRichard\data\recordings\Treated_group\study_id_1073\video_answers_transposed.csv"
QUIZ_FILE       = r"D:\City College Dropbox\Melanie Victoria Adler\Personal\Education_Grant\PhysicsMaterial\Fall2024experimentRichard\data\content\Class 1 - Quiz.xlsx"
QUIZ_COLUMN       = "Question"         
LINKS_COLUMN      = "52617"            
EMPLID_COLUMN     = "52614"            
EMBEDDING_MODEL   = "all-MiniLM-L6-v2"
TRANSCRIPT_DIR    = Path("transcripts")
OPTION_COL_PREFIX = "Option_"
WHISPER_MODEL     = "base"
DEVICE            = "cpu"
COMPUTE_TYPE      = "int8"
AUDIO_DIR         = Path("audio")
# New output filename (original name + _with_similarity)
OUTPUT_FILE_NAME  = "links_with_similarity.csv"
OUTPUT_DIR        = Path(r"D:\City College Dropbox\Melanie Victoria Adler\Personal\Education_Grant\PhysicsMaterial\Fall2024experimentRichard\data")
# ─────────────────────────────────────────────

TRANSCRIPT_DIR.mkdir(exist_ok=True)
AUDIO_DIR.mkdir(exist_ok=True)

# ... [Keep extract_video_id, load_video_data, get_transcript, load_quiz, etc. functions the same as your original script] ...

def extract_video_id(url: str) -> str | None:
    if not isinstance(url, str): return None
    url = url.strip()
    m = re.search(r"(?:v=|youtu\.be/|shorts/)([A-Za-z0-9_-]{11})", url)
    return m.group(1) if m else None

def get_transcript_from_youtube(video_id: str) -> str | None:
    try:
        from youtube_transcript_api import YouTubeTranscriptApi
        transcript = YouTubeTranscriptApi.get_transcript(video_id, languages=["en", "en-US", "en-GB"])
        return " ".join(seg["text"] for seg in transcript).strip()
    except: return None

def get_transcript(video_id: str) -> str | None:
    cache_path = TRANSCRIPT_DIR / f"{video_id}.txt"
    if cache_path.exists(): return cache_path.read_text(encoding="utf-8")
    text = get_transcript_from_youtube(video_id)
    if text:
        cache_path.write_text(text, encoding="utf-8")
        return text
    return None # Simplified for brevity, you can keep your WhisperX fallback here

def load_quiz(filepath: str) -> tuple[list[str], list[str]]:
    df = pd.read_excel(filepath)
    option_cols = [c for c in df.columns if c.startswith(OPTION_COL_PREFIX)]
    combined_texts, display_texts = [], []
    for _, row in df.iterrows():
        question = str(row[QUIZ_COLUMN]).strip()
        if not question or question.lower() == "nan": continue
        options = " ".join(str(row[c]).strip() for c in option_cols if pd.notna(row[c]))
        combined_texts.append(f"{question} {options}".strip())
        display_texts.append(question)
    return combined_texts, display_texts

def main():
    print("=" * 60)
    print("  YouTube Quiz Matcher (Similarity In-Place)")
    print("=" * 60)

    # 1. Load the original file to modify
    original_df = pd.read_csv(LINKS_FILE, dtype=str)
    
    # 2. Load quiz questions
    quiz_combined, _ = load_quiz(QUIZ_FILE)
    
    # 3. Collect unique video transcripts
    unique_vids = {}
    all_urls = original_df[LINKS_COLUMN].dropna().unique()
    
    print(f"--- Transcribing {len(all_urls)} unique video links ---")
    for url in all_urls:
        vid = extract_video_id(url)
        if vid and vid not in unique_vids:
            text = get_transcript(vid)
            if text:
                unique_vids[vid] = text

    # 4. Generate Embeddings
    from sentence_transformers import SentenceTransformer
    from sklearn.metrics.pairwise import cosine_similarity
    
    model = SentenceTransformer(EMBEDDING_MODEL)
    
    # Embed Questions
    q_matrix = model.encode(quiz_combined, convert_to_numpy=True)
    
    # Embed unique transcripts
    vid_ids = list(unique_vids.keys())
    vid_texts = list(unique_vids.values())
    
    if not vid_texts:
        print("No transcripts found. Cannot compute similarity.")
        return

    vid_matrix = model.encode(vid_texts, show_progress_bar=True, convert_to_numpy=True)
    
    # 5. Calculate Similarity Matrix (Questions x Videos)
    sim_matrix = cosine_similarity(q_matrix, vid_matrix)
    
    # Calculate Mean Similarity for each unique video (mean across all questions)
    # This results in one value per unique video ID
    mean_sims_per_vid = np.mean(sim_matrix, axis=0) 
    vid_sim_lookup = dict(zip(vid_ids, mean_sims_per_vid))

    # 6. Map results back to every row in the original dataframe
    def get_row_similarity(url):
        vid = extract_video_id(str(url))
        return vid_sim_lookup.get(vid, 0.0) # Return 0.0 if no transcript was found

    print("\n📊 Mapping mean similarities to original rows...")
    original_df['mean_quiz_similarity'] = original_df[LINKS_COLUMN].apply(get_row_similarity)

    # 7. Save the updated file
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    save_path = OUTPUT_DIR / OUTPUT_FILE_NAME
    original_df.to_csv(save_path, index=False)

    print(f"\n✅ Success! Updated file saved to: {save_path}")
    print(original_df[[EMPLID_COLUMN, LINKS_COLUMN, 'mean_quiz_similarity']].head())

if __name__ == "__main__":
    main()