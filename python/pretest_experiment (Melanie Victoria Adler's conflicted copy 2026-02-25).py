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
from elicit_demographics import add_elicit_demographics

from pyelicit.command_line import parse_command_line_args
from pyelicit import elicit

sys.path.append(r"D:\City College Dropbox\Melanie Victoria Adler\Melanie V. Adler\Fall2025experimentRichard\code\python")
##
## MAIN
##

#%%
questions_xls = "../../data/selfreport/Force_Concept_Inventory_1990.xlsx"
questions = pd.read_excel(questions_xls)
study_description = "In this survey, you will be asked to answer a set of physics questions. Afterward, you will be able to give us feedback on the whole course."
study_title = 'Physics questions and feedback'

FontSize = '20'
FontSize_answer_options = '17';
FontSize_demographics = '25'

NUM_REGISTERED_USERS = 0
NUM_ANONYMOUS_USERS = 500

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
                        redirect_close_on_url="https://www.google.com/",
                        data="Put some data here, we don't really care about it.",
                        principal_investigator_user_id=user_investigator.id)


study_object = elicit_object.add_study(study=dict(study_definition=study_definition_description))

#
# Create a Protocol Definition
#

# Define protocol
protocol_definition_descriptiopn = dict(name=study_title,
                               definition_data="whatever you want here",
                               summary="Answer physics questions.",
                               description=study_description,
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
                                                            Text=("{{center|{{style|font-size: " + FontSize + "px;|You will first answer a few questions about yourself, followed by 15 physics questions.{{n}}" +
                                                                  "After that, you will have the chance to give us feedback on these assignements.{{n}}}}}}"))))]))
    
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



#%%
# Trial 2: demographics
trial_object,component_object = add_elicit_demographics(elicit_object,study_object,protocol_object,phase_object,FontSize_demographics,FontSize_answer_options)
trials.append(trial_object)


#%% Trial 3: Pretest questions

trial_definition_specification = dict(trial_definition=dict(name='Pretest_Questions', definition_data=dict(TrialType='Pretest_Questions')))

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
                                                                Header=dict(HeaderLabel='{{center|Questions}}')))]))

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
                                                            Text=("{{center|{{style|font-size: " + FontSize + "px;|You will now be asked to answer 15 questions about what you know of physics.{{n}}" + 
                                                                  "Please answer truthfully, and do not google any questions.{{n}} " +
                                                                  "We want to know how much you have learnt this semester.{{n}} " +
                                                                  "This won't be graded and it won't affect your course grade.}}}}" ))))]))
    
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

post_questions = questions.loc[questions["Position"] == "Pretest"]
    
print('Creating questions: ' + str(post_questions.shape[0]))
#iterate over questions    
for q_idx in post_questions['Relative_number']:
    question_number = post_questions.loc[post_questions['Relative_number'] == q_idx]
    

    options = [question_number['Option A'].values[0].strip(),
               question_number['Option B'].values[0].strip(),
               question_number['Option C'].values[0].strip(),
               question_number['Option D'].values[0].strip(),
               question_number['Option E'].values[0].strip()]
    
    question = question_number['Question'].values[0].strip()
    
    No_correct_options = int(question_number['No correct options'].values[0])
    
    qid = question_number['Global_number'].to_string(index=False).strip()
    
    trial_object,question_component_objects = add_question_trial("Pretest_Questions",study_object,protocol_object,phase_object,qid,question,options,No_correct_options,FontSize_answer_options,'Questions')
    
    pre_questions_trials.append(trial_object)  


#%% Motivational Questionnaire
# Trial: Question

trials_motivation_intro = []

# Trial definition
trial_definition_specification =  dict(trial_definition=dict(name='Feedback_Questions', definition_data=dict(TrialType='Feedback_Questions')))
trial_object = elicit_object.add_trial_definition(trial_definition=trial_definition_specification,
                                               study_definition_id=study_object.id,
                                               protocol_definition_id=protocol_object.id,
                                               phase_definition_id=phase_object.id)
# save trial to later define trial orders
trials_motivation_intro.append(trial_object)

# Component definition: Header Label
component_definition_description = dict(name='HeaderLabel',
                                        definition_data=dict(
                                                Instruments=[dict(
                                                        Instrument=dict(
                                                                Header=dict(HeaderLabel='{{center|Feedback}}')))]))

# Component addition: add the component to the trial
component_object = elicit_object.add_component(component=dict(component=component_definition_description),
                                 study_definition_id=study_object.id,
                                 protocol_definition_id=protocol_object.id,
                                 phase_definition_id=phase_object.id,
                                 trial_definition_id=trial_object.id)


component_definition_description = dict(name='TextBlock',
                                            definition_data=dict(
                                                Instruments=[dict(
                                                    Instrument=dict(
                                                        TextBlock=dict(
                                                            Text=("{{center|{{style|font-size: " + FontSize + "px;|Please give us feedback on the whole course.}}}}"))))]))
    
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
    dict(Id='0', Label='1 Strongly disagree', Selected='0'),
    dict(Id='1', Label='2', Selected='0'),
    dict(Id='2', Label='3', Selected='0'),
    dict(Id='3', Label='4 ', Selected='0'),
    dict(Id='4', Label='5 Strongly agree', Selected='0'),

]
trials_motivation = []
# Filter cognitive load questions
cognitive_load_questions = questions.loc[questions["Position"] == "Feedback"]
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
        header_text="{{center|Feedback}}",
        likert_question=question_text,
        likert_items=standard_likert_items
    )

    trials_motivation.append(trial_obj)


component_definition_description =  dict(name='Freetext',
                                 definition_data=dict(
                                                 Layout=dict(Type='column',
                                                             ColumnWidthPercent=['30', '70']),
                                                 Instruments=[dict(
                                                         Instrument=dict(
                                                                Freetext=dict(
                                                                        BoxHeight=None,
                                                                        BoxWidth=None,
                                                                        Label="If we kept using video assignments in this course, what would you change?",
                                                                        LabelPosition='left',
                                                                        isOptional=1,
                                                                        Resizable=None,
                                                                        Validation='.+')))],
                                                 Stimuli=[]))

# Component addition: add the component to the trial
component_object = elicit_object.add_component(component=dict(component=component_definition_description),
                                               study_definition_id=study_object.id,
                                               protocol_definition_id=protocol_object.id,
                                               phase_definition_id=phase_object.id,
                                               trial_definition_id=trial_object.id)

component_definition_description =  dict(name='Freetext',
                                 definition_data=dict(
                                                 Layout=dict(Type='column',
                                                             ColumnWidthPercent=['30', '70']),
                                                 Instruments=[dict(
                                                         Instrument=dict(
                                                                Freetext=dict(
                                                                        BoxHeight=None,
                                                                        BoxWidth=None,
                                                                        Label="Any other feedback?",
                                                                        LabelPosition='left',
                                                                        Resizable=None,
                                                                        isOptional=1,
                                                                        Validation='.+')))],
                                                 Stimuli=[]))

# Component addition: add the component to the trial
component_object = elicit_object.add_component(component=dict(component=component_definition_description),
                                               study_definition_id=study_object.id,
                                               protocol_definition_id=protocol_object.id,
                                               phase_definition_id=phase_object.id,
                                               trial_definition_id=trial_object.id)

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

component_definition_description = dict(name='TextBlock',
                                            definition_data=dict(
                                                Instruments=[dict(
                                                    Instrument=dict(
                                                        TextBlock=dict(
                                                            Text=("{{center|{{style|font-size: " + FontSize + "px;|Thank you!!.}}}}"))))]))
    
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
        trials_motivation_intro_id = get_trial_id(trials_motivation_intro)
        trials_motivation_id = get_trial_id(trials_motivation,"shuffle")        
        trial_eoe_id = get_trial_id(trials_eoe)

        # 2. Concatenate full sequence of trials
        trial_id = trials_id + trial_pre_questions_id + trials_motivation_intro_id + trials_motivation_id + trial_eoe_id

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
