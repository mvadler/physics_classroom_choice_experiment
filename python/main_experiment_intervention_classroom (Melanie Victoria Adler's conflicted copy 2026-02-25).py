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
from urllib.parse import quote
from pyelicit.command_line import parse_command_line_args
from pyelicit import elicit

sys.path.append(r"D:\City College Dropbox\Melanie Victoria Adler\Personal\Education_Grant\PhysicsMaterial\Fall2025experimentRichard\code\python")

#%% PARAMETERS
lab = "Lab 7 Buoyancy"

topic = "Buoyancy"

video_number = 3;

study_title = 'Choosing the learning material'

study_description = "In this assignment you'll watch a video about " + topic + ". Following that, you will have to answer some questions related to the video, the lab and the lecture. After that, you will answer some questions about the video and your experience."

study_instructions = "We will capture the x and y position of your eyes with your webcam, but we will not record your face. There is no need for you to change your background, that won't be recorded."

study_summary = 'Physics videos and learning'

study_introduction = (
    "In this assignment, you will first watch an educational video. Then, you will have to answer a few questions about your experience.{{n}}" + 
    "Afterward, you will respond to questions about the video and how much you learnt from the lab, the lecture and the video.{{n}} "
    "While you watch the video we will measure your facial movements using your webcam.{{n}}{{n}}"
    "{{b|You will need:}}{{n}}"
    "Webcam{{n}}"
    "Play sound on computer{{n}}"
    "Chrome browser"
)
lab_encoded = quote(lab)   

#%%

##
## MAIN
##

questions_xls = "../../data/selfreport/Questions_1.xlsx"
questions = pd.read_excel(
    r"D:\City College Dropbox\Melanie Victoria Adler\Melanie V. Adler\Fall2025experimentRichard\data\selfreport\Questions_1.xlsx",
    sheet_name=lab)

videos = pd.read_excel(
    r"D:\City College Dropbox\Melanie Victoria Adler\Melanie V. Adler\Fall2025experimentRichard\data\selfreport\videos\Videos_data.xlsx",
    sheet_name=lab)

video = videos.loc[videos["Number"] == video_number, "Muse Link"].values[0]

FontSize = '20'
FontSize_answer_options = '17';
FontSize_demographics = '25'

NUM_REGISTERED_USERS = 0
NUM_ANONYMOUS_USERS = 300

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
                        redirect_close_on_url = (
                            f"mailto:madler@ccny.cuny.edu?"
                            f"subject=Assignment%20{lab_encoded}."
                            f"&body=I%20just%20finished%20my%20Assignment%20{lab_encoded}%20submission."
                        ),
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


component_definition_description =  dict(name='Please enter your EmplID',
                                        definition_data=dict(
                                                Layout=dict(Type='row'),
                                                Instruments=[dict(
                                                        Instrument=dict(
                                                                Freetext=dict(
                                                                        BoxHeight=None,
                                                                        BoxWidth=None,
                                                                        Label=embed_elicit_fontsize("EmplID",FontSize),
                                                                        LabelPosition='top',
                                                                        Resizable=False,
                                                                        Validation='^[0-9]+$')))]))

# Component addition: add the component to the trial
component_object = elicit_object.add_component(component=dict(component=component_definition_description),
                                               study_definition_id=study_object.id,
                                               protocol_definition_id=protocol_object.id,
                                               phase_definition_id=phase_object.id,
                                               trial_definition_id=trial_object.id)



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
                                                                    StripZCoordinates=False,
                                                                    IncludeBlendshapes='',
                                                                    IncludeLandmarks = '',
                                                                    )))

trial_object = elicit_object.add_trial_definition(trial_definition=trial_definition_specification,
                                                  study_definition_id=study_object.id,
                                                  protocol_definition_id=protocol_object.id,
                                                  phase_definition_id=phase_object.id,
                                                  )

trials.append(trial_object)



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
                                                            Text=("{{center|{{style|font-size: " + FontSize + "px;| You will now watch the educational video you chose previously.{{n}}" + 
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
                                                    Header=dict(HeaderLabel='{{center|Submission received.}}')))]))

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
        trials_video_id = get_trial_id(trials_video)
        trials_cognitive_load_id = get_trial_id(cognitive_load_trials, 'shuffle')
        trials_posttest_question_intro_id = get_trial_id(posttest_question_intro_trials)
        trial_post_questions_id = get_trial_id(post_questions_trials, "shuffle")
        trial_eoe_id = get_trial_id(trials_eoe)

        # 2. Concatenate full sequence of trials
        trial_id = trials_id + trials_video_id + trials_cognitive_load_id + trials_posttest_question_intro_id + trial_post_questions_id + trial_eoe_id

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
