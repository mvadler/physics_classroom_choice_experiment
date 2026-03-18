# -*- coding: utf-8 -*-
"""
Example testing the radiobuttons
"""

import pprint
import sys
import csv
import json
import pandas as pd
from random import shuffle
from elicit_demographics_prolific import add_elicit_demographics

from pyelicit.command_line import parse_command_line_args
from pyelicit import elicit

sys.path.append(r"D:\City College Dropbox\Melanie Victoria Adler\Personal\Education_Grant\PhysicsMaterial\Fall2025experimentRichard\code\python")

#%% PARAMETERS
lab = "Lab 2 Vectors"
video_number = 6
redicrect_link = 'https://app.prolific.com/submissions/complete?cc=CMONL3KV'

study_title = 'Choosing the learning material'

study_description = """In this experiment you'll watch the Physics video that you previously chose. Following that, we are going to ask you some questions and then you will have to watch the entire video. After that you will answer some questions about the video and your experience."""

study_instructions = 'Once you click on participate, you will be given the consent form. We will then ask you some questions about you, followed by a webcam calibration so we can track your face movements. We do not record anything, we just capture your face and eyes position.'

study_summary = 'Physics videos and learning'

study_introduction = (
    "In this experiment, you will first watch the video that you chose. Then, you will answer a few questions before watching the full version of the video.{{n}}" + 
    " Afterward, you will respond to questions about the video and your overall experience.{{n}} "
    "While you watch the video we will measure your facial movements using your webcam.{{n}}{{n}}"
    "{{b|You will need:}}{{n}}"
    "Webcam{{n}}"
    "Play sound on computer{{n}}"
    "Chrome browser"
)
      

#%%

##
## MAIN
##

questions_xls = "../../data/selfreport/Questions_1.xlsx"
questions = pd.read_excel(
    r"D:\City College Dropbox\Melanie Victoria Adler\Personal\Education_Grant\PhysicsMaterial\Fall2025experimentRichard\data\selfreport\Questions_1.xlsx",
    sheet_name=lab)

videos = pd.read_excel(
    r"D:\City College Dropbox\Melanie Victoria Adler\Personal\Education_Grant\PhysicsMaterial\Fall2025experimentRichard\data\selfreport\videos\Videos_data.xlsx",
    sheet_name=lab)

video = videos.loc[videos["Number"] == video_number, "Muse Link"].values[0]

FontSize = '20'
FontSize_answer_options = '17';
FontSize_demographics = '25'

NUM_REGISTERED_USERS = 0
NUM_ANONYMOUS_USERS = 1000

pp = pprint.PrettyPrinter(indent=4)

arg_defaults = {
    "env": "prod",
    "env_file": "../prod.yaml",
}

# get the Elicit object to define the experiment
elicit_object = elicit.Elicit(parse_command_line_args(arg_defaults))

# Double-check that we have the right user: we need to be admin to create a study
user_investigator = elicit_object.assert_creator()

## useful functions

def get_trial_id(trial_list, shuffle_type=None):
    ids = [int(trial.id) for trial in trial_list]
    if shuffle_type == "shuffle":
        shuffle(ids)
    return ids

def embed_elicit_fontsize(str_input,FontSize):
    str_output = "{{style|font-size: " + str(FontSize) + "px;|" + str(str_input) + "}}"        
    return str_output

def convert_correct_option(no_options,no_correct_options):
    y = []
    for x in range(0,no_options):
        if x<no_correct_options: 
            y += [True]
        else:
            y += [False]
            
    return y


def add_likert_trial(elicit_object, study_object, protocol_object, phase_object,
                     trial_name, header_text, likert_question, likert_items, layout_type='column', column_width=['30', '70']):
    

    # 1️⃣ Create the trial definition
    trial_definition_spec = dict(
        trial_definition=dict(
            name="Cognitive_Load_Questionnaire",
            definition_data=dict(TrialType='LikertScale')
        )
    )

    trial_object = elicit_object.add_trial_definition(
        trial_definition=trial_definition_spec,
        study_definition_id=study_object.id,
        protocol_definition_id=protocol_object.id,
        phase_definition_id=phase_object.id
    )

    # 2️⃣ Optional: Add a header component
    if header_text:
        header_component_def = dict(
            name='HeaderLabel',
            definition_data=dict(
                Instruments=[dict(
                    Instrument=dict(Header=dict(HeaderLabel=header_text))
                )]
            )
        )

        elicit_object.add_component(
            component=dict(component=header_component_def),
            study_definition_id=study_object.id,
            protocol_definition_id=protocol_object.id,
            phase_definition_id=phase_object.id,
            trial_definition_id=trial_object.id
        )

    # 3️⃣ Add the Likert component
    likert_component_def = dict(
        name=trial_name,
        definition_data=dict(
            Layout=dict(Type=layout_type, ColumnWidthPercent=column_width),
            Instruments=[dict(
                Instrument=dict(
                    LikertScale=dict(
                        MaxNoOfScalings='1',
                        MinNoOfScalings='1',
                        HeaderLabel=likert_question,
                        Items=dict(Item=likert_items)
                    )
                )
            )],
            Stimuli=[]
        )
    )

    component_object = elicit_object.add_component(
        component=dict(component=likert_component_def),
        study_definition_id=study_object.id,
        protocol_definition_id=protocol_object.id,
        phase_definition_id=phase_object.id,
        trial_definition_id=trial_object.id
    )

    return trial_object, component_object



#%% question trials
def add_question_trial(trial_name,study_object,protocol_object,phase_object,qid,question,options,no_correct_options,FontSize_answer_options,trial_type):
    no_options = len(options)
    correct_options = convert_correct_option(no_options,no_correct_options)
    
    # Trial definition
    trial_definition_specification = dict(trial_definition=dict(name=trial_name, definition_data=dict(TrialType=trial_type)))
    
    trial_object = elicit_object.add_trial_definition(trial_definition=trial_definition_specification,
                                                   study_definition_id=study_object.id,
                                                   protocol_definition_id=protocol_object.id,
                                                   phase_definition_id=phase_object.id)
    
    
    # Component definition: Header Label
    component_definition_description = dict(name='HeaderLabel',
                                            definition_data=dict(
                                                    Instruments=[dict(
                                                            Instrument=dict(
                                                                    Header=dict(HeaderLabel='{{center|Question}}')))]))
    
    # Component addition: add the component to the trial
    component_object = add_component_to_trial(elicit_object,component_definition_description,study_object,protocol_object,phase_object,trial_object)  

    
    component_objects = []
    
    
    options_dict = []    
    # Create options
    for id in range(1,no_options+1):
        options_fontsize = embed_elicit_fontsize(options[id-1],FontSize_answer_options)
        options_dict.append(dict(Id=str(id),Label=options_fontsize,Selected='0',Correct=correct_options[id-1]))
    
    
    if no_correct_options>1:
        
        #append text indicating multiple answers may apply
       question_multi = question + "{{n}}" + embed_elicit_fontsize("(multiple options may apply)",15)
        
       component_definition = dict(name="qid=" + str(qid),
                                      definition_data=dict(
                                                Instruments=[dict(
                                                        Instrument=dict(
                                                                CheckBoxGroup=dict(
                                                                        Layout='Row',
                                                                        ColumnWidthPercent='0',
                                                                        QuestionsPerRow='1',
                                                                        MustAnswerCorrectly=False,
                                                                        ShowFeedback=False,
                                                                        ShowCorrectness=False,
                                                                        MaxNoOfSelections=str(no_options),
                                                                        MinNoOfSelections='1',
                                                                        HeaderLabel=question_multi,
                                                                        IsOptional='0',
                                                                        RandomizeOrder=True,
                                                                        Items=dict(Item=options_dict))))]))
    else:
       component_definition = dict(name="qid=" + str(qid),
                                     definition_data=dict(
                                            Instruments=[dict(
                                                    Instrument=dict(
                                                            RadioButtonGroup=dict(
                                                                    Layout='Row',
                                                                    ColumnWidthPercent='0',
                                                                    QuestionsPerRow='1',
                                                                    HeaderLabel=question,
                                                                    IsOptional='0',
                                                                    MustAnswerCorrectly=False,
                                                                    ShowFeedback=False,
                                                                    ShowCorrectness=False,
                                                                    RandomizeOrder=True,
                                                                    Items=dict(Item=options_dict))))]))

         
    component_object = add_component_to_trial(elicit_object,component_definition,study_object,protocol_object,phase_object,trial_object)  

    
    component_objects.append(component_object)

    return trial_object,component_objects;

def add_component_to_trial(elicit_object,component_definition_description,study_object,protocol_object,phase_object,trial_object):   
    component_object = elicit_object.add_component(component=dict(component=component_definition_description),
                                                     study_definition_id=study_object.id,
                                                     protocol_definition_id=protocol_object.id,
                                                     phase_definition_id=phase_object.id,
                                                     trial_definition_id=trial_object.id) 
    return component_object
    

#%%
#
# Add a new Study Definition
#

# Define study
study_definition_description = dict(title=study_title,
                        description=study_description,
                        version=1,
                        lock_question=1,
                        enable_previous=1,
                        allow_anonymous_users=True,  # allow taking the study without login
                        show_in_study_list=False,  # show in the (public) study list for anonymous protocols
                        footer_label="If you have any questions, you can email neuro@ccny.cuny.edu",
                        redirect_close_on_url= redicrect_link,
                        data="Put some data here, we don't really care about it.",
                        principal_investigator_user_id=user_investigator.id)


study_object = elicit_object.add_study(study=dict(study_definition=study_definition_description))

#
# Create a Protocol Definition
#

# Define protocol
protocol_definition_descriptiopn = dict(name=study_title,
                               definition_data="whatever you want here",
                               summary=study_summary,
                               description=study_description,
                               instructions=study_instructions,
                               active=True)

# Add protocol
protocol_object = elicit_object.add_protocol_definition(protocol_definition=dict(protocol_definition=protocol_definition_descriptiopn),
                                          study_definition_id=study_object.id)

#
# Add users to protocol
#

# Get a list of users who can participate in the study
study_participants = elicit_object.ensure_users(NUM_REGISTERED_USERS, NUM_ANONYMOUS_USERS, False)


# add users to protocol
elicit_object.add_users_to_protocol(study_object, protocol_object, study_participants)

#
# Add Phase Definition
#

# Define phase
phase_definition_description = dict(phase_definition=dict(definition_data="First phase of the experiment"))

# Add phase
phase_object = elicit_object.add_phase_definition(phase_definition=phase_definition_description,
                                    study_definition_id=study_object.id,
                                    protocol_definition_id=protocol_object.id)

#only define a single phase for this experiment
phases = [phase_object]

trials = []

#%% Welcome
trial_definition_specification = dict(trial_definition=dict(name='Welcome', definition_data=dict(TrialType='Welcome')))

trial_object = elicit_object.add_trial_definition(trial_definition=trial_definition_specification,
                                               study_definition_id=study_object.id,
                                               protocol_definition_id=protocol_object.id,
                                               phase_definition_id=phase_object.id)

trials.append(trial_object)

# Component definition: Header Label
component_definition_description = dict(name='HeaderLabel',
                                        definition_data=dict(
                                                Instruments=[dict(
                                                        Instrument=dict(
                                                                Header=dict(HeaderLabel='{{center|Welcome}}')))]))

# Component addition: add the component to the trial
component_object = elicit_object.add_component(component=dict(component=component_definition_description),
                                 study_definition_id=study_object.id,
                                 protocol_definition_id=protocol_object.id,
                                 phase_definition_id=phase_object.id,
                                 trial_definition_id=trial_object.id)


    # Component defintioion: TextBlock
component_definition_description = dict(name='TextBlock',
                                            definition_data=dict(
                                                Instruments=[dict(
                                                    Instrument=dict(
                                                        TextBlock=dict(
                                                            Text=("{{center|{{style|font-size: " + FontSize + "px;|" + study_introduction + "{{n}} }}}}" ))))]))
    
    # Component addition: add the component to the trial
component_object = elicit_object.add_component(component=dict(component=component_definition_description),
                                                   study_definition_id=study_object.id,
                                                   protocol_definition_id=protocol_object.id,
                                                   phase_definition_id=phase_object.id,
                                                   trial_definition_id=trial_object.id)

monitor = dict(name='Monitor', definition_data=dict(
                                        Instruments=[dict(
                                               Instrument=dict(
                                                       Monitor=dict(
                                                           MouseTracking=True,
                                                           KeyboardTracking=True,
                                                           )))]))

elicit_object.add_component(component=dict(component=monitor),
                             study_definition_id=study_object.id,
                             protocol_definition_id=protocol_object.id,
                             phase_definition_id=phase_object.id,
                             trial_definition_id=trial_object.id)


#%% Trial 1: Consent Form Slide
trial_definition_specification = dict(trial_definition=dict(name='Consent form', definition_data=dict(TrialType='Consent form')))

trial_object = elicit_object.add_trial_definition(
    trial_definition=trial_definition_specification,
    study_definition_id=study_object.id,
    protocol_definition_id=protocol_object.id,
    phase_definition_id=phase_object.id
)

trials.append(trial_object)

# Header component
header_component = dict(
    name='HeaderLabel',
    definition_data=dict(
        Instruments=[dict(
            Instrument=dict(
                Header=dict(HeaderLabel='{{center|Consent Form}}')
            )
        )]
    )
)

elicit_object.add_component(
    component=dict(component=header_component),
    study_definition_id=study_object.id,
    protocol_definition_id=protocol_object.id,
    phase_definition_id=phase_object.id,
    trial_definition_id=trial_object.id
)

# Text Block component
consent_text_1 = (
    "{{left|{{b|THE CITY UNIVERSITY OF NEW YORK}}}}{{n}}"
    "{{left|{{i|The City College of New York}}}}{{n}}"
    "{{left|{{i|Department of Biomedical Engineering}}}}{{n}}"
    "{{left|{{b|INTERNET BASED INFORMED CONSENT}}}}{{n}}"
    "{{left|{{b|Title of Research Study:}} The role of attention in video-based learning (Online)}}{{n}}"
    "{{left|{{b|Principal Investigator:}} Lucas C. Parra, Ph.D.}}{{n}}"
    "{{left|Professor of Biomedical Engineering}}{{n}}"
    "{{left|You are being asked to voluntarily participate in this research study, being a healthy adult who can clearly read and understand the following instructions and explanations.}}{{n}}"
    "{{left|{{b|Purpose:}}}}{{n}}"
    "{{left|The purpose of this research study is to investigate basic visual perception when watching video clips. In particular, we are interested in how the video and sound influences eye movements.}}{{n}}"
    "{{left|If you agree to participate, we will ask you to do the following:}}{{n}}"
    "{{left|{{b|Procedures:}}}}{{n}}"
    "{{left|• Before the experiment starts, we will ask questions about yourself (age, gender, etc.). GPA and Academic Motivation Scale Questionnaires will only be asked for those participants that are current students.}}{{n}}"
    "{{left|• Your eye or face movements may be captured by your webcam. We will not store any pictures or videos of you, we will only record where on the screen you are looking. To this end you will carry out a short calibration procedure.}}{{n}}"
    "{{left|• Your mouse and keyboard movements may be captured.}}{{n}}"
    "{{left|• You may have to watch short video clips, in which you will need headphones or speakers.}}{{n}}"
    "{{left|• After the video we may ask you questions about the material.}}{{n}}"
    "{{left|• We may ask you to answer some questionnaires regarding your motivation.}}{{n}}"
    "{{left|• We may ask you to answer some questionnaires regarding the cognitive load required to solve the task presented.}}{{n}}"
    "{{left|• We may ask you to complete a working memory capacity task.}}{{n}}"
    "{{left|• We may ask you questions about your experience using some tools for education.}}{{n}}"
    "{{left|• You may be asked to write short text summaries or notes related to the videos to help us better understand your learning strategy.}}{{n}}"
    "{{left|The experiment is estimated to take approximately 15-45 min. After the completion of the entire experiment, you will be shown a unique code on our website. You will be asked to copy/paste this code into this recruitment website. After our manual verification of this code you will receive compensation equivalent to $12-$20 per hour. We reserve up to 3 days to manually verify this code.}}{{n}}"
    "{{left|{{b|Potential Risks or Discomforts:}}}}{{n}}"
    "{{left|There are only minimal risks involved in the participation of this study. Participant recruitment websites such as Prolific do not give access to any personal identifying information, nevertheless as with any online activity, there is a minimal risk of breach of confidentiality. The application that extracts your eye gaze position runs locally on your computer and no images are transferred over the internet to any other computer. However, as with any online activity there is a theoretical risk of breach of confidentiality if for instance your computer security is breached.}}{{n}}"
    "{{left|{{b|Data Recorded:}}}}{{n}}"
    "{{left|During the experiment we will record your eye movements and no picture/videos of your person will be recorded. We will store all answers to questions, but there will be no information linking your answers to your person. Since recruitment websites like Prolific handle all your identifying information, we have no way of identifying or contacting you after this experiment. We will make our best efforts to maintain confidentiality of any information that is collected during this research study. Any information from individual participants will not be disclosed unless required by law. Since this website handles all your identifying information, we have no way of identifying or contacting you after this experiment.}}{{n}}"
    "{{left|{{b|Future Use:}}}}{{n}}"
    "{{left|We might use the information collected from you as part of this study for future research by the researchers of this study and by other researchers. Your information will have a code instead of your name or other information that could identify you. You will be asked later in this form about your choice of whether or not to allow this future use.}}{{n}}"
    "{{left|{{b|Participant Choice for Future Use of Information:}}}}{{n}}"
    "{{left|Please indicate below if you permit the researchers to use your information as described above for future research.}}{{n}}"

    )

consent_text_2 = (
    "{{left|{{b|Questions, Comments or Concerns:}}}}{{n}}"
    "{{left|Your participation in this research is voluntary. If you have any questions, you can contact Prof. Lucas Parra at parra@ccny.cuny.edu or 212-650-7211. If you have any questions about your rights as a research participant or if you would like to talk to someone other than the researchers, you can contact CUNY Research Compliance Administrator at 646-664-8918 or HRPP@cuny.edu.}}{{n}}"
    "{{left|By clicking the ‘Next’ button below, you confirm that you have read this consent form and agree to take part in the study.}}"
)
    
text_component = dict(
    name='ConsentTextBlock',
    definition_data=dict(
        Instruments=[dict(
            Instrument=dict(
                TextBlock=dict(Text=consent_text_1)
            )
        )]
    )
)

component_object = elicit_object.add_component(
    component=dict(component=text_component),
    study_definition_id=study_object.id,
    protocol_definition_id=protocol_object.id,
    phase_definition_id=phase_object.id,
    trial_definition_id=trial_object.id
)

component_definition = dict(name='Consent_1',
                            definition_data=dict(
                                            Layout=dict(Type='column',
                                                        ColumnWidthPercent=['30', '70']),
                                            Instruments=[dict(
                                                Instrument=dict(
                                                    RadioButtonGroup=dict(
                                                            HeaderLabel='I agree to allow my information to be used by the researchers of this study for future research.',
                                                            QuestionsPerRow='3',
                                                            IsOptional='0',
                                                            RandomizeOrder = False, # randomize the order of the Items
                                                            AnswerOnce = False, # allow the user to only answer once and then disable the instrument
                                                            MustAnswerCorrectly = False, # user can only progress if they answered correctly
                                                            ShowFeedback = False, # show feedback about the instrument
                                                            ShowCorrectness = False, # show which one was correct or incorrect
                                                            Items=dict(
                                                                    Item=[dict(Id='1',Label='Yes',Selected='1',Correct=False),
                                                                          dict(Id='0',Label='No',Selected='0',Correct=False)]))))],
                                          Stimuli=[]))
                        
component_object = elicit_object.add_component(component=dict(component=component_definition),
                                 study_definition_id=study_object.id,
                                 protocol_definition_id=protocol_object.id,
                                 phase_definition_id=phase_object.id,
                                 trial_definition_id=trial_object.id)

component_definition = dict(name='Consent_2',
                            definition_data=dict(
                                            Layout=dict(Type='column',
                                                        ColumnWidthPercent=['30', '70']),
                                            Instruments=[dict(
                                                Instrument=dict(
                                                    RadioButtonGroup=dict(
                                                            HeaderLabel='I agree to allow my information to be shared with other researchers for future research.',
                                                            QuestionsPerRow='3',
                                                            IsOptional='0',
                                                            RandomizeOrder = False, # randomize the order of the Items
                                                            AnswerOnce = False, # allow the user to only answer once and then disable the instrument
                                                            MustAnswerCorrectly = False, # user can only progress if they answered correctly
                                                            ShowFeedback = False, # show feedback about the instrument
                                                            ShowCorrectness = False, # show which one was correct or incorrect
                                                            Items=dict(
                                                                    Item=[dict(Id='1',Label='Yes',Selected='1',Correct=False),
                                                                          dict(Id='0',Label='No',Selected='0',Correct=False)]))))],
                                          Stimuli=[]))
                        
component_object = elicit_object.add_component(component=dict(component=component_definition),
                                 study_definition_id=study_object.id,
                                 protocol_definition_id=protocol_object.id,
                                 phase_definition_id=phase_object.id,
                                 trial_definition_id=trial_object.id)

component_definition_description = dict(name='CheckboxGroup',
                                        definition_data=dict(
                                            Layout=dict(Type='column',
                                                        ColumnWidthPercent=['30', '70']),
                                            Instruments=[dict(
                                                Instrument=dict(
                                                        CheckBoxGroup=dict(
                                                            HeaderLabel='I do NOT agree to allow my information to be used for future research.',
                                                            MaxNoOfSelections='1',
                                                            MinNoOfSelections='0',
                                                            RandomizeOrder=False,
                                                            Items=dict(
                                                                Item=[
                                                                      dict(Id='0',Label='I do NOT agree to allow my information to be used for future research.',Selected='0'),
                                                                      dict(Id='1',Label='I DO agree to allow my information to be used for future research.',Selected='1')]))))],
                                      Stimuli=[]))

# Component addition: add the component to the trial
component_object = elicit_object.add_component(component=dict(component=component_definition_description),
                                               study_definition_id=study_object.id,
                                               protocol_definition_id=protocol_object.id,
                                               phase_definition_id=phase_object.id,
                                               trial_definition_id=trial_object.id)

text_component = dict(
    name='ConsentTextBlock',
    definition_data=dict(
        Instruments=[dict(
            Instrument=dict(
                TextBlock=dict(Text=consent_text_2)
            )
        )]
    )
)

component_object = elicit_object.add_component(
    component=dict(component=text_component),
    study_definition_id=study_object.id,
    protocol_definition_id=protocol_object.id,
    phase_definition_id=phase_object.id,
    trial_definition_id=trial_object.id
)

#%%
# Trial 2: Demographics
trial_object,component_object = add_elicit_demographics(elicit_object,study_object,protocol_object,phase_object,FontSize_demographics,FontSize_answer_options)
trials.append(trial_object)


#%% Trial 3: Landmarker calibration
#

trial_definition_specification = dict(trial_definition=dict(name='Landmarker calibration',
                                                            definition_data=dict(
                                                                    TrialType='Calibration',
                                                                    type='NewComponent::FaceLandmarkCalibration',
                                                                    # number of faces expected in the interface
                                                                    NumberOfFaces=1,
                                                                    Landmarks=True,  # return Landmark data
                                                                    Blendshapes=True,  # return Blendshape data
                                                                    FaceTransformation=True, # indicate if the affine transform should be performed or not                                                                    
                                                                    CalibrationDuration=5, # duration of face within view measured in seconds
                                                                    MaximumSendRateHz=30,
                                                                    StripZCoordinates=True,
                                                                    IncludeBlendshapes='',
                                                                    IncludeLandmarks = '',
                                                                    )))

trial_object = elicit_object.add_trial_definition(trial_definition=trial_definition_specification,
                                                  study_definition_id=study_object.id,
                                                  protocol_definition_id=protocol_object.id,
                                                  phase_definition_id=phase_object.id,
                                                  )

trials.append(trial_object)


#%% Trial 4: Pretest questions

trial_definition_specification = dict(trial_definition=dict(name='Pretest Questions', definition_data=dict(TrialType='Pretest_Questions')))

trial_object = elicit_object.add_trial_definition(trial_definition=trial_definition_specification,
                                               study_definition_id=study_object.id,
                                               protocol_definition_id=protocol_object.id,
                                               phase_definition_id=phase_object.id)

trials.append(trial_object)

# Component definition: Header Label
component_definition_description = dict(name='HeaderLabel',
                                        definition_data=dict(
                                                Instruments=[dict(
                                                        Instrument=dict(
                                                                Header=dict(HeaderLabel='{{center|Pre Questions}}')))]))

# Component addition: add the component to the trial
component_object = elicit_object.add_component(component=dict(component=component_definition_description),
                                 study_definition_id=study_object.id,
                                 protocol_definition_id=protocol_object.id,
                                 phase_definition_id=phase_object.id,
                                 trial_definition_id=trial_object.id)


    # Component defintioion: TextBlock
component_definition_description = dict(name='TextBlock',
                                            definition_data=dict(
                                                Instruments=[dict(
                                                    Instrument=dict(
                                                        TextBlock=dict(
                                                            Text=("{{center|{{style|font-size: " + FontSize + "px;| You will now have to answer 10 questions so we can assess your knowledge on the matter before you watch the video. {{n}}" +
                                                                  "Please do not google the questions. {{n}}" + 
                                                                  "Answer truthfully to your knowledge.{{n}} }}}}" ))))]))
    
    # Component addition: add the component to the trial
component_object = elicit_object.add_component(component=dict(component=component_definition_description),
                                                   study_definition_id=study_object.id,
                                                   protocol_definition_id=protocol_object.id,
                                                   phase_definition_id=phase_object.id,
                                                   trial_definition_id=trial_object.id)

monitor = dict(name='Monitor', definition_data=dict(
                                        Instruments=[dict(
                                               Instrument=dict(
                                                       Monitor=dict(
                                                           MouseTracking=True,
                                                           KeyboardTracking=True,
                                                           )))]))

elicit_object.add_component(component=dict(component=monitor),
                             study_definition_id=study_object.id,
                             protocol_definition_id=protocol_object.id,
                             phase_definition_id=phase_object.id,
                             trial_definition_id=trial_object.id)


# Trial definition
pre_questions_trials = []

pre_questions = questions.loc[questions["Position"] == "Pre"]

print('Creating questions: ' + str(pre_questions.shape[0]))
#iterate over questions    
for q_idx in pre_questions['Relative_number']:
    question_number = pre_questions.loc[pre_questions['Relative_number'] == q_idx]
    

    options = [question_number['Option A'].values[0].strip(),
               question_number['Option B'].values[0].strip(),
               question_number['Option C'].values[0].strip(),
               question_number['Option D'].values[0].strip()]
    
    question = question_number['Question'].values[0].strip()
    
    No_correct_options = int(question_number['No correct options'].values[0])
    
    qid = question_number['Global_number'].to_string(index=False).strip()
    
    trial_object,question_component_objects = add_question_trial("Pretest_questions",study_object,protocol_object,phase_object,qid,question,options,No_correct_options,FontSize_answer_options,'Questions')
    
    pre_questions_trials.append(trial_object)  


#%% Trial 5: Educational video
trials_video = []
trial_definition_specification = dict(trial_definition=dict(name='Video', definition_data=dict(TrialType='Video')))

trial_object = elicit_object.add_trial_definition(trial_definition=trial_definition_specification,
                                               study_definition_id=study_object.id,
                                               protocol_definition_id=protocol_object.id,
                                               phase_definition_id=phase_object.id)

trials_video.append(trial_object)

# Component definition: Header Label
component_definition_description = dict(name='HeaderLabel',
                                        definition_data=dict(
                                                Instruments=[dict(
                                                        Instrument=dict(
                                                                Header=dict(HeaderLabel='{{center|Educational Video}}')))]))

# Component addition: add the component to the trial
component_object = elicit_object.add_component(component=dict(component=component_definition_description),
                                 study_definition_id=study_object.id,
                                 protocol_definition_id=protocol_object.id,
                                 phase_definition_id=phase_object.id,
                                 trial_definition_id=trial_object.id)


    # Component defintioion: TextBlock
component_definition_description = dict(name='TextBlock',
                                            definition_data=dict(
                                                Instruments=[dict(
                                                    Instrument=dict(
                                                        TextBlock=dict(
                                                            Text=("{{center|{{style|font-size: " + FontSize + "px;| You will now watch the educational video we have for you.{{n}}" + 
                                                                  "Please pay attention to the video and keep your face uncovered. We will track your face and eyes, but will not store any recordings.{{n}}" + 
                                                                  "You will be asked questions about the material later.{{n}} }}}}" ))))]))
    
    # Component addition: add the component to the trial
component_object = elicit_object.add_component(component=dict(component=component_definition_description),
                                                   study_definition_id=study_object.id,
                                                   protocol_definition_id=protocol_object.id,
                                                   phase_definition_id=phase_object.id,
                                                   trial_definition_id=trial_object.id)

monitor = dict(name='Monitor', definition_data=dict(
                                        Instruments=[dict(
                                               Instrument=dict(
                                                       Monitor=dict(
                                                           MouseTracking=True,
                                                           KeyboardTracking=True,
                                                           )))]))

elicit_object.add_component(component=dict(component=monitor),
                             study_definition_id=study_object.id,
                             protocol_definition_id=protocol_object.id,
                             phase_definition_id=phase_object.id,
                             trial_definition_id=trial_object.id)


#
# Trial definition
trial_definition_specification = dict(trial_definition=dict(name='Video page', definition_data=dict(TrialType='Video page')))

trial_object = elicit_object.add_trial_definition(trial_definition=trial_definition_specification,
                                                  study_definition_id=study_object.id,
                                                  protocol_definition_id=protocol_object.id,
                                                  phase_definition_id=phase_object.id)
# save trial to later define trial orders
trials_video.append(trial_object)

# Component definition: Header Label
header_component_definition = dict(name='HeaderLabel',
                                         definition_data=dict(
                                             Instruments=[dict(
                                                 Instrument=dict(
                                                     Header=dict(
                                                         HeaderLabel='')))]))
# Component addition: add the component to the trial
elicit_object.add_component(component=dict(component=header_component_definition),
                                            study_definition_id=study_object.id,
                                            protocol_definition_id=protocol_object.id,
                                            phase_definition_id=phase_object.id,
                                            trial_definition_id=trial_object.id)
# Define video component

video_component_definition = dict(name='education',
                                  definition_data=dict(
                                      Layout = dict(Type='row'),
                                      Instruments = [],
                                      Stimuli=[dict(Label='{{center|Please watch the following video.}}',
                                                    Type='video/mp4',
                                                    IsPausable=False,
                                                    IsOptional=False,
                                                    IsReplayable=True,
                                                    MaxReplayCount=1,
                                                    URI=video)]))

elicit_object.add_component(component=dict(component=video_component_definition),
                                           study_definition_id=study_object.id,
                                           protocol_definition_id=protocol_object.id,
                                           phase_definition_id=phase_object.id,
                                           trial_definition_id=trial_object.id)    


#%% Trial 6: Post video questionnaires

trial_definition_specification = dict(trial_definition=dict(name='Cognitive Questions', definition_data=dict(TrialType='Cognitive_Questions')))

trial_object = elicit_object.add_trial_definition(trial_definition=trial_definition_specification,
                                               study_definition_id=study_object.id,
                                               protocol_definition_id=protocol_object.id,
                                               phase_definition_id=phase_object.id)

trials_video.append(trial_object)

# Component definition: Header Label
component_definition_description = dict(name='HeaderLabel',
                                        definition_data=dict(
                                                Instruments=[dict(
                                                        Instrument=dict(
                                                                Header=dict(HeaderLabel='{{center|Questions about you}}')))]))

# Component addition: add the component to the trial
component_object = elicit_object.add_component(component=dict(component=component_definition_description),
                                 study_definition_id=study_object.id,
                                 protocol_definition_id=protocol_object.id,
                                 phase_definition_id=phase_object.id,
                                 trial_definition_id=trial_object.id)


    # Component defintioion: TextBlock
component_definition_description = dict(name='TextBlock',
                                            definition_data=dict(
                                                Instruments=[dict(
                                                    Instrument=dict(
                                                        TextBlock=dict(
                                                            Text=("{{center|{{style|font-size: " + FontSize + "px;| We will now ask you some questions about your experience with the video and the experiment.{{n}}" + 
                                                                  "Please answer truthfully.{{n}} }}}}" ))))]))
    
    # Component addition: add the component to the trial
component_object = elicit_object.add_component(component=dict(component=component_definition_description),
                                                   study_definition_id=study_object.id,
                                                   protocol_definition_id=protocol_object.id,
                                                   phase_definition_id=phase_object.id,
                                                   trial_definition_id=trial_object.id)

monitor = dict(name='Monitor', definition_data=dict(
                                        Instruments=[dict(
                                               Instrument=dict(
                                                       Monitor=dict(
                                                           MouseTracking=True,
                                                           KeyboardTracking=True,
                                                           )))]))

elicit_object.add_component(component=dict(component=monitor),
                             study_definition_id=study_object.id,
                             protocol_definition_id=protocol_object.id,
                             phase_definition_id=phase_object.id,
                             trial_definition_id=trial_object.id)



# Define standard Likert items for normal questions
standard_likert_items = [
    dict(Id='0', Label='1: Not at all true', Selected='0'),
    dict(Id='1', Label='2', Selected='0'),
    dict(Id='2', Label='3', Selected='0'),
    dict(Id='3', Label='4: Somewhat true', Selected='0'),
    dict(Id='4', Label='5', Selected='0'),
    dict(Id='5', Label='6', Selected='0'),
    dict(Id='6', Label='7: Very true', Selected='0')
]
cognitive_load_trials = []
# Filter cognitive load questions
cognitive_load_questions = questions.loc[questions["Position"] == "Cognitive Load Questionnaire"]
print('Creating questions: ' + str(cognitive_load_questions.shape[0]))

# Loop through questions in your dataframe
for q_idx in cognitive_load_questions['Relative_number']:
    question_number = cognitive_load_questions.loc[cognitive_load_questions['Relative_number'] == q_idx]
    qid = question_number['Global_number'].to_string(index=False).strip()
    question_text = question_number['Question'].values[0].strip()

    # Use qid as a unique trial name
    trial_name = f"Likert_qid_{qid}"

    trial_obj, component_obj = add_likert_trial(
        elicit_object=elicit_object,
        study_object=study_object,
        protocol_object=protocol_object,
        phase_object=phase_object,
        trial_name=trial_name,  # make it unique
        header_text="{{center|Survey}}",
        likert_question=question_text,
        likert_items=standard_likert_items
    )

    cognitive_load_trials.append(trial_obj)


#%% Add the 3 extra Likert questions after the dataframe questions

extra_likert_questions = [
    {
        "header": "{{center|Survey}}",
        "question": "In the video that I just finished I invested:",
        "items": [
            dict(Id=str(i), Label=label, Selected='0')
            for i, label in enumerate([
                "Very, very low mental effort", "Very low mental effort", "Low mental effort",
                "Rather low mental effort", "Neither low nor high mental effort", "Rather high mental effort",
                "High mental effort", "Very high mental effort", "Very, very high mental effort"
            ])
        ]
    },
    {
        "header": "{{center|Survey}}",
        "question": "The video that just finished was",
        "items": [
            dict(Id=str(i), Label=label, Selected='0')
            for i, label in enumerate([
                "Very, very easy", "Very easy", "Easy", "Rather easy", 
                "Neither easy nor difficult", "Rather difficult", "Difficult", "Very difficult", "Very, very difficult"
            ])
        ]
    },
    {
        "header": "{{center|Survey}}",
        "question": "How much did you concentrate during the video?",
        "items": [
            dict(Id=str(i), Label=label, Selected='0')
            for i, label in enumerate([
                "Very, very little", "Very little", "Little", "Rather little", 
                "Neither little nor much", "Rather much", "Much", "Very much", "Very, very much"
            ])
        ]
    }
]

for extra in extra_likert_questions:
    trial_obj, component_obj = add_likert_trial(
        elicit_object=elicit_object,
        study_object=study_object,
        protocol_object=protocol_object,
        phase_object=phase_object,
        trial_name="Cognitive_Load_Question",  # short trial name
        header_text=extra['header'],
        likert_question=extra['question'],
        likert_items=extra['items']
    )
    cognitive_load_trials.append(trial_obj)


#%% Trial 7: Posttest questions

posttest_question_intro_trials = []
trial_definition_specification = dict(trial_definition=dict(name='Posttest_Questions', definition_data=dict(TrialType='Posttest_Questions')))

trial_object = elicit_object.add_trial_definition(trial_definition=trial_definition_specification,
                                               study_definition_id=study_object.id,
                                               protocol_definition_id=protocol_object.id,
                                               phase_definition_id=phase_object.id)

posttest_question_intro_trials.append(trial_object)

# Component definition: Header Label
component_definition_description = dict(name='HeaderLabel',
                                        definition_data=dict(
                                                Instruments=[dict(
                                                        Instrument=dict(
                                                                Header=dict(HeaderLabel='{{center|Questions about the video}}')))]))

# Component addition: add the component to the trial
component_object = elicit_object.add_component(component=dict(component=component_definition_description),
                                 study_definition_id=study_object.id,
                                 protocol_definition_id=protocol_object.id,
                                 phase_definition_id=phase_object.id,
                                 trial_definition_id=trial_object.id)


    # Component defintioion: TextBlock
component_definition_description = dict(name='TextBlock',
                                            definition_data=dict(
                                                Instruments=[dict(
                                                    Instrument=dict(
                                                        TextBlock=dict(
                                                            Text=("{{center|{{style|font-size: " + FontSize + "px;|Finally, you will now asked to answer 10 questions about the material to assess how much you learnt from the video.{{n}}" + 
                                                                  "Again, please answer truthfully, and do not google any questions.{{n}} }}}}" ))))]))
    
    # Component addition: add the component to the trial
component_object = elicit_object.add_component(component=dict(component=component_definition_description),
                                                   study_definition_id=study_object.id,
                                                   protocol_definition_id=protocol_object.id,
                                                   phase_definition_id=phase_object.id,
                                                   trial_definition_id=trial_object.id)

monitor = dict(name='Monitor', definition_data=dict(
                                        Instruments=[dict(
                                               Instrument=dict(
                                                       Monitor=dict(
                                                           MouseTracking=True,
                                                           KeyboardTracking=True,
                                                           )))]))

elicit_object.add_component(component=dict(component=monitor),
                             study_definition_id=study_object.id,
                             protocol_definition_id=protocol_object.id,
                             phase_definition_id=phase_object.id,
                             trial_definition_id=trial_object.id)
# Trial definition
post_questions_trials = []

post_questions = questions.loc[questions["Position"] == "Post"]
    
print('Creating questions: ' + str(post_questions.shape[0]))
#iterate over questions    
for q_idx in post_questions['Relative_number']:
    question_number = post_questions.loc[post_questions['Relative_number'] == q_idx]
    

    options = [question_number['Option A'].values[0].strip(),
               question_number['Option B'].values[0].strip(),
               question_number['Option C'].values[0].strip(),
               question_number['Option D'].values[0].strip()]
    
    question = question_number['Question'].values[0].strip()
    
    No_correct_options = int(question_number['No correct options'].values[0])
    
    qid = question_number['Global_number'].to_string(index=False).strip()
    
    trial_object,question_component_objects = add_question_trial("Posttest_Questions",study_object,protocol_object,phase_object,qid,question,options,No_correct_options,FontSize_answer_options,'Questions')
    
    post_questions_trials.append(trial_object)  


#%% Trial 5: End of experiment page
trials_eoe = []
# Trial definition
trial_definition_specification = dict(trial_definition=dict(name='End of experiment', definition_data=dict(TrialType='EOE')))
trial_object = elicit_object.add_trial_definition(trial_definition=trial_definition_specification,
                                               study_definition_id=study_object.id,
                                               protocol_definition_id=protocol_object.id,
                                               phase_definition_id=phase_object.id)

# save trial to later define trial orders
trials_eoe.append(trial_object)


# Component definition: Header Label
component_definition_description = dict(name='HeaderLabel',
                            definition_data=dict(
                                    Instruments=[dict(
                                            Instrument=dict(
                                                    Header=dict(HeaderLabel='{{center|Thank you for your participation}}')))]))

# Component addition: add the component to the trial
component_object = elicit_object.add_component(component=dict(component=component_definition_description),
                                 study_definition_id=study_object.id,
                                 protocol_definition_id=protocol_object.id,
                                 phase_definition_id=phase_object.id,
                                 trial_definition_id=trial_object.id)



component_definition_description = dict(name='End of experiment',
                            definition_data=dict(
                                    Instruments=[dict(
                                            Instrument=dict(
                                                    EndOfExperiment=dict()))]))

# Component addition: add the component to the trial
component_object = elicit_object.add_component(component=dict(component=component_definition_description),
                                               study_definition_id=study_object.id,
                                               protocol_definition_id=protocol_object.id,
                                               phase_definition_id=phase_object.id,
                                               trial_definition_id=trial_object.id)


  
#%% Add Trial Orders to the study       
if sum((NUM_ANONYMOUS_USERS, NUM_REGISTERED_USERS)) > 0:
    for anonymous_participant in range(sum((NUM_ANONYMOUS_USERS, NUM_REGISTERED_USERS))):
        
        trials_id = get_trial_id(trials)
        trial_pre_questions_id = get_trial_id(pre_questions_trials, "shuffle")
        trials_video_id = get_trial_id(trials_video)
        trials_cognitive_load_id = get_trial_id(cognitive_load_trials, 'shuffle')
        trials_posttest_question_intro_id = get_trial_id(posttest_question_intro_trials)
        trial_post_questions_id = get_trial_id(post_questions_trials, "shuffle")
        trial_eoe_id = get_trial_id(trials_eoe)

        # 2. Concatenate full sequence of trials
        trial_id = trials_id + trial_pre_questions_id + trials_video_id + trials_cognitive_load_id + trials_posttest_question_intro_id + trial_post_questions_id + trial_eoe_id

        # 3. Create trial order object
        trial_order_specification_anonymous = dict(
            trial_order=dict(sequence_data=",".join(map(str, trial_id)))
        )

        # 4. Add to Elicit
        trial_order_object = elicit_object.add_trial_order(
            trial_order=trial_order_specification_anonymous,
            study_definition_id=study_object.id,
            protocol_definition_id=protocol_object.id,
            phase_definition_id=phase_object.id
        )

        print(trial_order_specification_anonymous)


#%% Add a new Phase Order

phase_sequence_data = ",".join([str(phase_definition.id) for phase_definition in phases])

phase_order_specification = dict(phase_order=dict(sequence_data=phase_sequence_data,
                                               user_id=user_investigator.id))

phase_order_object = elicit_object.add_phase_order(phase_order=phase_order_specification,
                                     study_definition_id=study_object.id,
                                     protocol_definition_id=protocol_object.id)

# %% print some basic details about the experiment
print('Study id: ' + str(study_object.id))
print('Protocol id: ' + str(str(protocol_object.id)))
print('Phase ids: ' , end='')
for phase_id in range(0, len(phases)):
    print(str(phases[phase_id].id) + ', ', end='')
print('')
print('Trial ids: ' , end='')
for trial_id in range(0, len(trials)):
    print(str(trials[trial_id].id) + ', ', end='')
print('')    

print('Added ' + str(len(study_participants)) + ' users to the protocol')
print('User ids: ', end='')
for user_id in range(0, len(study_participants)):
    print(str(study_participants[user_id].id) + ', ', end='')
print('')

print('Study link: ', end='')
print(('https://elicit-experiment.com/studies/' + str(study_object.id) + '/protocols/'  + str(protocol_object.id)))
