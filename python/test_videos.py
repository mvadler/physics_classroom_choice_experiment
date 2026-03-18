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
##
## MAIN
##

video_6 = 'https://cdn.muse.ai/u/3zbCgyA/fdb992f24baea97eeb11d387fb4420aa9f0becce2ab309be30bb61db79b3f57a/videos/video.mp4'
video_5 = 'https://cdn.muse.ai/u/3zbCgyA/15175b755c765f7b28853d9f23584bc3e2deaec7fbd66c7b40845bfed06540a4/videos/video.mp4'
# video_4 = 'https://cdn.muse.ai/u/3zbCgyA/d87e355b1ba6d12b95c3598c217e5a59d20b27f83863cce3831a60ba216dc8c1/videos/video.mp4'
video_3 = 'https://cdn.muse.ai/u/3zbCgyA/33d0b22eda95a08991f1ccffda4fe797ad86aace0f97cd0bf9ce59332d90a7b5/videos/video.mp4'
# video_2 = 'https://cdn.muse.ai/u/3zbCgyA/5ed2bbd2a49d5664bc44f6bba602b0379bf95eec2b6f18454e9f7e7d799ffa15/videos/video.mp4'
video_1 = 'https://cdn.muse.ai/u/3zbCgyA/154449f2b81bc975a1ce0e8d8ca57982259c7cdcbfd69ddd696c7276d6734b4c/videos/video.mp4'

#%%
questions_xls = "../../data/selfreport/Questions_1.xlsx"
questions = pd.read_excel(questions_xls)
educational_video_url = video_6


FontSize = '20'
FontSize_answer_options = '17';
FontSize_demographics = '25'

NUM_REGISTERED_USERS = 0
NUM_ANONYMOUS_USERS = 100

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

#%% question trials
def add_question_trial(study_object,protocol_object,phase_object,qid,question,options,no_correct_options,FontSize_answer_options,trial_type):
    no_options = len(options)
    correct_options = convert_correct_option(no_options,no_correct_options)
    
    # Trial definition
    trial_definition_specification = dict(trial_definition=dict(name=("qid=" + str(qid)), definition_data=dict(TrialType=trial_type)))
    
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
study_definition_description = dict(title='Physics videos and questions',
                        description="""In this experiment you'll watch 4 snippets of videos and choose 1. Following that, you'll have to watch the entire video..""",
                        version=1,
                        lock_question=1,
                        enable_previous=1,
                        allow_anonymous_users=True,  # allow taking the study without login
                        show_in_study_list=False,  # show in the (public) study list for anonymous protocols
                        footer_label="If you have any questions, you can email neuro@ccny.cuny.edu",
                        redirect_close_on_url="https://app.prolific.com/submissions/complete?cc=CAYSIFAT",
                        data="Put some data here, we don't really care about it.",
                        principal_investigator_user_id=user_investigator.id)


study_object = elicit_object.add_study(study=dict(study_definition=study_definition_description))

#
# Create a Protocol Definition
#

# Define protocol
protocol_definition_descriptiopn = dict(name='Physics videos and questions',
                               definition_data="whatever you want here",
                               summary="Choosing a phhysics video and answering questions about the video.",
                               description='In this experiment you will watch 1 video. Following that, you will have to answer some questions about the video. This is to understand how entertaining the videos are.',
                               instructions='One you click on participate, you will be given the consent form.',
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
                                                            Text=("{{center|{{style|font-size: " + FontSize + "px;|In this experiment you will watch the video you previously chose.{{n}}" + 
                                                                  "Play sound on computer{{n}}" +
                                                                  "Chrome browser{{n}}}}}}" ))))]))
    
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
consent_text = (
    "{{left|{{b|THE CITY UNIVERSITY OF NEW YORK}}}}{{n}}"
    "{{left|{{i|The City College of New York}}}}{{n}}"
    "{{left|{{i|Department of Biomedical Engineering}}}}{{n}}{{n}}"
    "{{left|{{b|INTERNET BASED INFORMED CONSENT}}}}{{n}}{{n}}"
    "{{left|{{b|Title of Research Study:}} Eye movements during video watching}}{{n}}"
    "{{left|{{b|Principal Investigator:}} Lucas C. Parra, Ph.D.}}{{n}}"
    "{{left|Professor of Biomedical Engineering}}{{n}}{{n}}"
    "{{left|You are being asked to voluntarily participate in this research study, being a healthy adult who can clearly read and understand the following instructions and explanations.}}{{n}}{{n}}"
    "{{left|{{b|Purpose:}}}}{{n}}"
    "{{left|The purpose of this research study is to investigate basic visual perception when watching video clips. In particular, we are interested in how the video and sound influences eye movements.}}{{n}}{{n}}"
    "{{left|{{b|Procedures:}}}}{{n}}"
    "{{left|• Before the experiment starts, we will ask questions about yourself (age, gender, etc.).}}{{n}}"
    "{{left|• Your eye movements will be captured by your webcam. We will not store any pictures or videos of you, we will only record where on the screen you are looking. To this end you will carry out a short calibration procedure.}}{{n}}"
    "{{left|• You will watch short video clips, in which you will need headphones or speakers.}}{{n}}"
    "{{left|• After the video we will ask you questions about the material.}}{{n}}{{n}}"
    "{{left|The experiment is estimated to take approximately 10-15 min. After the completion of the entire experiment, you will be shown a unique code on our website. You will be asked to copy/paste this code into this recruitment website (Amazon Mechanical Turk or Prolific). After our manual verification of this code you will receive compensation equivalent to $5-$15 per hour. We reserve up to 3 days to manually verify this code.}}{{n}}{{n}}"
    "{{left|{{b|Potential Risks or Discomforts:}}}}{{n}}"
    "{{left|There are only minimal risks involved in the participation of this study. Participant recruitment websites such as Amazon Mechanical Turk or Prolific do not give access to any personal identifying information. Nevertheless, as with any online activity, there is a minimal risk of breach of confidentiality. The application that extracts your eye gaze position runs locally on your computer and no images are transferred over the internet to any other computer. However, as with any online activity there is a theoretical risk of breach of confidentiality if for instance your computer security is breached.}}{{n}}{{n}}"
    "{{left|{{b|Data Recorded:}}}}{{n}}"
    "{{left|During the experiment we will record your eye movements and no pictures/videos of your person will be recorded. We will store all answers to questions, but there will be no information linking your answers to your person. We will make our best efforts to maintain confidentiality of any information that is collected during this research study. Any information from individual participants will not be disclosed unless required by law. Since this website handles all your identifying information, we have no way of identifying or contacting you after this experiment.}}{{n}}{{n}}"
    "{{left|{{b|Questions, Comments or Concerns:}}}}{{n}}"
    "{{left|Your participation in this research is voluntary. If you have any questions, you can contact Prof. Lucas Parra at parra@ccny.cuny.edu or 212-650-7211. If you have any questions about your rights as a research participant or if you would like to talk to someone other than the researchers, you can contact CUNY Research Compliance Administrator at 646-664-8918 or HRPP@cuny.edu.}}{{n}}{{n}}"
    "{{left|If you agree to participate in this research study please press the next button.}}"
)

text_component = dict(
    name='ConsentTextBlock',
    definition_data=dict(
        Instruments=[dict(
            Instrument=dict(
                TextBlock=dict(Text=consent_text)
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
# Trial 2: demographics
#trial_object,component_object = add_elicit_demographics(elicit_object,study_object,protocol_object,phase_object,FontSize_demographics,FontSize_answer_options)
#trials.append(trial_object)


# #%% Trial 1: Landmarker calibration
# #

# trial_definition_specification = dict(trial_definition=dict(name='Landmarker calibration',
#                                                             definition_data=dict(
#                                                                     TrialType='Calibration',
#                                                                     type='NewComponent::FaceLandmarkCalibration',
#                                                                     # number of faces expected in the interface
#                                                                     NumberOfFaces=1,
#                                                                     Landmarks=True,  # return Landmark data
#                                                                     Blendshapes=True,  # return Blendshape data
#                                                                     FaceTransformation=True, # indicate if the affine transform should be performed or not                                                                    
#                                                                     CalibrationDuration=5, # duration of face within view measured in seconds
#                                                                     MaximumSendRateHz=30,
#                                                                     StripZCoordinates=True,
#                                                                     IncludeBlendshapes='',
#                                                                     IncludeLandmarks = '',
#                                                                     )))

# trial_object = elicit_object.add_trial_definition(trial_definition=trial_definition_specification,
#                                                   study_definition_id=study_object.id,
#                                                   protocol_definition_id=protocol_object.id,
#                                                   phase_definition_id=phase_object.id,
#                                                   )

# trials.append(trial_object)


#%% Trial 2: Educational video
#
# Trial definition
trial_definition_specification = dict(trial_definition=dict(name='Video page', definition_data=dict(TrialType='Video page')))

trial_object = elicit_object.add_trial_definition(trial_definition=trial_definition_specification,
                                                  study_definition_id=study_object.id,
                                                  protocol_definition_id=protocol_object.id,
                                                  phase_definition_id=phase_object.id)
# save trial to later define trial orders
trials.append(trial_object)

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
                                      Stimuli=[dict(Label='{{center|Please watch the video you chose, below.}}',
                                                    Type='video/mp4',
                                                    IsPausable=False,
                                                    IsOptional=False,
                                                    IsReplayable=True,
                                                    MaxReplayCount=1,
                                                    URI=educational_video_url)]))

elicit_object.add_component(component=dict(component=video_component_definition),
                                           study_definition_id=study_object.id,
                                           protocol_definition_id=protocol_object.id,
                                           phase_definition_id=phase_object.id,
                                           trial_definition_id=trial_object.id)    


#%% Trial 3: Radiobutton group

# # Trial definition
# questions_trials = []
    
# print('Creating questions: ' + str(questions.shape[0]))
# #iterate over questions    
# for q_idx in questions['Number']:
#     question_number = questions.loc[questions['Number'] == q_idx]
    

#     options = [question_number['Option A'].values[0].strip(),
#                question_number['Option B'].values[0].strip(),
#                question_number['Option C'].values[0].strip(),
#                question_number['Option D'].values[0].strip()]
    
#     question = question_number['Question'].values[0].strip()
    
#     No_correct_options = int(question_number['No correct options'].to_string(index=False).strip())
    
#     qid = question_number['Number'].to_string(index=False).strip()
    
#     trial_object,question_component_objects = add_question_trial(study_object,protocol_object,phase_object,qid,question,options,No_correct_options,FontSize_answer_options,'Questions')
    
#     questions_trials.append(trial_object)  

#%% Trial 2: Radiobutton group (feedback)

# Trial definition
trial_definition_specification = dict(trial_definition=dict(name='feedback test', definition_data=dict(TrialType='RadiobuttonGroup page')))

trial_object = elicit_object.add_trial_definition(trial_definition=trial_definition_specification,
                                               study_definition_id=study_object.id,
                                               protocol_definition_id=protocol_object.id,
                                               phase_definition_id=phase_object.id)
# save trial to later define trial orders
trials.append(trial_object)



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


component_definition = dict(name='Question_1',
                            definition_data=dict(
                                Layout=dict(Type='column',
                                            ColumnWidthPercent=['30', '70']),
                                Instruments=[dict(
                                    Instrument=dict(
                                        RadioButtonGroup=dict(
                                            HeaderLabel='Have you seen this video before?',
                                            QuestionsPerRow='1',
                                            IsOptional='0',
                                            RandomizeOrder=False,
                                            AnswerOnce=False,
                                            MustAnswerCorrectly=False,
                                            ShowFeedback=False,
                                            ShowCorrectness=False,
                                            Items=dict(
                                                Item=[
                                                    dict(Id='1', Label='Yes', Selected='0',Correct=False),
                                                    dict(Id='2', Label='No', Selected='0',Correct=False)
                                                ]
                                            )
                                        )
                                    )
                                )],
                                Stimuli=[]))

component_object = elicit_object.add_component(
    component=dict(component=component_definition),
    study_definition_id=study_object.id,
    protocol_definition_id=protocol_object.id,
    phase_definition_id=phase_object.id,
    trial_definition_id=trial_object.id
)

component_definition = dict(name='Question_2',
                            definition_data=dict(
                                Layout=dict(Type='column',
                                            ColumnWidthPercent=['30', '70']),
                                Instruments=[dict(
                                    Instrument=dict(
                                        RadioButtonGroup=dict(
                                            HeaderLabel='Did you like the video?',
                                            QuestionsPerRow='1',
                                            IsOptional='0',
                                            RandomizeOrder=False,
                                            AnswerOnce=False,
                                            MustAnswerCorrectly=False,
                                            ShowFeedback=False,
                                            ShowCorrectness=False,
                                            Items=dict(
                                                Item=[
                                                    dict(Id='1', Label='Yes', Selected='0',Correct=False),
                                                    dict(Id='2', Label='No', Selected='0',Correct=False),
                                                    dict(Id='3', Label='Neutral', Selected='0',Correct=False)
                                                ]
                                            )
                                        )
                                    )
                                )],
                                Stimuli=[]))

component_object = elicit_object.add_component(
    component=dict(component=component_definition),
    study_definition_id=study_object.id,
    protocol_definition_id=protocol_object.id,
    phase_definition_id=phase_object.id,
    trial_definition_id=trial_object.id
)

component_definition = dict(name='Question_3',
                            definition_data=dict(
                                Layout=dict(Type='column',
                                            ColumnWidthPercent=['30', '70']),
                                Instruments=[dict(
                                    Instrument=dict(
                                        RadioButtonGroup=dict(
                                            HeaderLabel='How much did you know about the topic before watching?',
                                            QuestionsPerRow='1',
                                            IsOptional='0',
                                            RandomizeOrder=False,
                                            AnswerOnce=False,
                                            MustAnswerCorrectly=False,
                                            ShowFeedback=False,
                                            ShowCorrectness=False,
                                            Items=dict(
                                                Item=[
                                                    dict(Id='1', Label='Nothing', Selected='0',Correct=False),
                                                    dict(Id='2', Label='A little', Selected='0',Correct=False),
                                                    dict(Id='3', Label='Some', Selected='0',Correct=False),
                                                    dict(Id='4', Label='A lot', Selected='0',Correct=False)
                                                ]
                                            )
                                        )
                                    )
                                )],
                                Stimuli=[]))

component_object = elicit_object.add_component(
    component=dict(component=component_definition),
    study_definition_id=study_object.id,
    protocol_definition_id=protocol_object.id,
    phase_definition_id=phase_object.id,
    trial_definition_id=trial_object.id
)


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
        #trial_questions_id = get_trial_id(questions_trials, "shuffle")
        trial_eoe_id = get_trial_id(trials_eoe)

        # 2. Concatenate full sequence of trials
        trial_id = trials_id  + trial_eoe_id #trial_questions_id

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
