# -*- coding: utf-8 -*-
"""
Online learning study prolific intervention
"""

import sys
import pprint
import sys
import csv
import json
from random import shuffle

from pyelicit.command_line import parse_command_line_args
from pyelicit import elicit

import pandas as pd
pd.set_option("display.max_colwidth", 10000)

pp = pprint.PrettyPrinter(indent=4)

NUM_REGISTERED_USERS = 10
NUM_ANONYMOUS_USERS = 10
NUM_AUTO_CREATED_USERS= 10

FontSize = '25';
FontSize_demographics = '20';
FontSize_answer_options = '17';

arg_defaults = {
    "env": "prod",
    "env_file": "../prod.yaml",
}

# get the Elicit object to define the experiment
elicit_object = elicit.Elicit(parse_command_line_args(arg_defaults))

# Double-check that we have the right user: we need to be admin to create a study
user_investigator = elicit_object.assert_creator()

#%% Add a new Study Definition
#

do_questions = True
# Define study
# Define study
study_definition_description = dict(title='Consent Form',
                        description='Consent Form',
                        version=1,
                        lock_question=1,
                        enable_previous=1,
                        allow_anonymous_users=(NUM_AUTO_CREATED_USERS>0 or NUM_ANONYMOUS_USERS>0),  # allow taking the study without login
                        show_in_study_list=True,  # show in the (public) study list for anonymous protocols
                        max_auto_created_users=NUM_AUTO_CREATED_USERS, # up to ten workerId created users
                        footer_label="If you have any questions, you can email neuro@ccny.cuny.edu.",
                        redirect_close_on_url= "", #elicit_object.elicit_api.api_url + "/participant",
                        data="Put some data here, we don't really care about it.",
                        principal_investigator_user_id=user_investigator.id)


study_object = elicit_object.add_study(study=dict(study_definition=study_definition_description))



instructions = dict(instructionsHtml = "<ul>" + 
                                       "<li>Please press Participate to read the consent form.</li> </ul>")

#
# Create a Protocol Definition
#
# Define protocol
protocol_definition_descriptiopn = dict(name='Consent Form',
                                       definition_data=instructions,
                                       summary='Consent Form',
                                       description="",
                                       active=True)

# Add protocol
protocol_object = elicit_object.add_protocol_definition(protocol_definition=dict(protocol_definition=protocol_definition_descriptiopn),
                                          study_definition_id=study_object.id)

#
# Add users to protocol
#

# Get a list of users who can participate in the study (the ones that have already registered in the system)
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

def convert_correct_option(no_options,no_correct_options):
    y = []
    for x in range(0,no_options):
        if x<no_correct_options: 
            y += [True]
        else:
            y += [False]
            
    return y

def get_trial_id(trials,doShuffle=""):
    trial_id = []
    if len(trials)>0:
        for trial in trials:   
            if trial.get("id") != None:
               trial_id += [int(trial.id)]               
               
    if len(trial_id)>0:
       if doShuffle == "shuffle":
           shuffle(trial_id)

    return trial_id

def embed_elicit_fontsize(str_input,FontSize):
    str_output = "{{style|font-size: " + str(FontSize) + "px;|" + str(str_input) + "}}"        
    return str_output
    
#%% question trials
def add_question_trial(study_object,protocol_object,phase_object,qid,question,options,no_correct_options,FontSize_answer_options):
    no_options = len(options)
    correct_options = convert_correct_option(no_options,no_correct_options)
    
    # Trial definition
    trial_definition_specification = dict(trial_definition=dict(name=("qid=" + str(qid)), definition_data=dict(TrialType='Question')))
    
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
    component_object = elicit_object.add_component(component=dict(component=component_definition_description),
                                     study_definition_id=study_object.id,
                                     protocol_definition_id=protocol_object.id,
                                     phase_definition_id=phase_object.id,
                                     trial_definition_id=trial_object.id)
    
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

         
    component_object = elicit_object.add_component(component=dict(component=component_definition),
                                             study_definition_id=study_object.id,
                                             protocol_definition_id=protocol_object.id,
                                             phase_definition_id=phase_object.id,
                                             trial_definition_id=trial_object.id)
    
    component_objects.append(component_object)

    return trial_object,component_objects;


#%% add the consent form
trial_definition_specification = dict(trial_definition=dict(name='Consent form', definition_data=dict(TrialType='Consent form')))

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
                                                                Header=dict(HeaderLabel='{{center|Consent form}}')))]))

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
                                                        Text=("{{center|{{b|THE CITY UNIVERSITY OF NEW YORK}}{{n}}" + 
                                                              "{{i|The City College of New York}}{{n}}" + 
                                                              "{{i|Department of Biomedical Engineering}}}}{{n}}" + 
                                                              "{{n}}" + 
                                                              "{{center|{{b|INTERNET BASED INFORMED CONSENT}}}}{{n}}" + 
                                                              "{{n}}" + 
                                                              "{{center|Title of Research Study: The role of attention in video-based learning (Classrooms){{n}}" + 
                                                              "Principle Investigator: Lucas C. Parra, Ph.D.{{n}}" + 
                                                              "Professor of Biomedical Engineering}}{{n}}" + 
                                                              "{{center|You are being asked to voluntarily participate in this research study, being a healthy adult who can clearly read and understand the following instructions and explanations.{{n}}"+
                                                              "You are invited to participate because you are currently taking a college-level class in either science, technology, engineering or math (STEM)}}{{n}}"+
                                                              "{{center|{{b|{{u|Purpose:}}}}}}{{n}}" + 
                                                              "{{center|The purpose of this research study is to investigate the effect of online supporting material. In particular, we are interested in how effective it is to watch online videos at home to better understand difficult STEM topics.{{n}} " + 
                                                              "If you agree to participate, we will ask you to do the following:}}{{n}}"+
                                                              "{{center|{{b|{{u|Procedures:}}}}}}{{n}}" + 
                                                              "{{center|   - Before the experiment starts, we will ask questions about yourself (age, gender, etc.).}}{{n}}" +
                                                              "{{center|   - Your eye or face movements may be captured by your webcam. We will not store any pictures or videos of you, we will only record where on the screen you are looking. To this end you will carry out a short calibration procedure.}}{{n}}" +
                                                              "{{center|   - Your mouse and keyboard movements may be captured.}}{{n}}" +                                                              
                                                              "{{center|   - We may ask you to answer some questionnaires regarding your motivation.{{n}}}}{{n}}" + 
                                                              "{{center|   - We may ask you to answer some questionnaires regarding the cognitive load required to solve the task presented.{{n}}}}{{n}}" + 
                                                              "{{center|   - We may ask you to complete a working memory capacity task.}}{{n}}"+
                                                              "{{center|   - You will be asked to watch a short video clip related to the class material.}}{{n}}"+
                                                              "{{center|   - We may ask you questions about your experience using some tools for education and a quiz testing your understanding of the material.}}{{n}}"+
                                                              "{{center|   - The experiment is estimated to take approximately 10-20 min for every assignment (each lab will have one assignment). }}{{n}}"+
                                                              "{{center|   - If you decide not to participate, you will have to complete the same assignments and your data won’t be analyzed.}}{{n}}"+
                                                              "{{center|   - Submitted assignments will be required for completion of the lab course, in addition to customary assignment such as lab report.}}{{n}}" + 
                                                              "{{center|If you agree to participate, you will also consent to the instructor sharing your current GPA, Midterm and Finals scores.}}{{n}}" + 
                                                              "{{center|{{b|{{u|Potential Risks or Discomforts:}}}}}}{{n}}" + 
                                                              "{{center|There are only minimal risks involved in the participation of this study. Your participation in this study has no effect on how the class will be taught or graded.}}{{n}}" +
                                                              "{{center|Your identity will be encrypted, we will store your data under another identification number, but there is a theoretical risk that this information will be accidentally disclosed.}}{{n}}" + 
                                                              "{{center|All information will be kept without linking it to your identity and analysis will be completed after final grades have been determined. We won’t share any personal identifying information or exam scores and grades.}}{{n}}" + 
                                                              "{{center|Nevertheless, there is a minimal risk of breach of confidentiality in the exam information. A potential benefit of this study is that the videos will help you perform better in class.}}{{n}}"+
                                                              "{{center|{{b|{{u|Data recorded:}}}}}}{{n}}" + 
                                                              "{{center|During the experiment we will record your scores as usual. We will store all answers to questions, but there will be no information linking your answers to your person.}}{{n}}" + 
                                                              "{{center|We will make our best efforts to maintain confidentiality of any information that is collected during this research study. Any information from individual participants will not be disclosed unless required by law.}}{{n}}" +
                                                              "{{center|{{b|{{u|Participants’ Rights:}}}}}}{{n}}" + 
                                                              "{{center|   - Your participation in this research study is entirely voluntary. If you decide not to participate, there will be no penalty to you, and you will not lose any benefits to which you are otherwise entitled.}}{{n}} " +
                                                              "{{center|   - If you decide not to participate, you will receive physics exercise assignments prepared by the professor.}}{{n}}" +
                                                              "{{center|   - You can decide to withdraw your consent and stop participating in the research at any time, without any penalty.}}{{n}}" +
                                                              "{{center|   - Your participation in this study will have no effect on grading of the course. {{n}}}}{{n}}" + 
                                                              "{{center|{{b|{{u|Questions, Comments or Concerns:}}}}}}{{n}}" + 
                                                              "{{center|Your participation in this research is voluntary. If you have any questions, you can contact Prof. Lucas Parra at parra@ccny.cuny.edu or (212) 650-7211.{{n}}" +
                                                              "If you have any questions about your rights as a research participant or if you would like to talk to someone other than the researchers, you can contact CUNY Research Compliance Administrator at 646-664-8918 or HRPP@cuny.edu.}}{{n}}{{n}}"
                                                              ))))]))

# Component addition: add the component to the trial
component_object = elicit_object.add_component(component=dict(component=component_definition_description),
                                               study_definition_id=study_object.id,
                                               protocol_definition_id=protocol_object.id,
                                               phase_definition_id=phase_object.id,
                                               trial_definition_id=trial_object.id)

component_definition_description =  dict(name='FirstName',
                                        definition_data=dict(
                                                Instruments=[dict(
                                                        Instrument=dict(
                                                                Freetext=dict(
                                                                        BoxHeight=None,
                                                                        BoxWidth=None,
                                                                        Label="{{style|font-size: 25 px;|First Name*}}",
                                                                        LabelPosition='left',
                                                                        Resizable=False,
                                                                        isOptional='0',
                                                                        Validation='.+')))]))

# Component addition: add the component to the trial
component_object = elicit_object.add_component(component=dict(component=component_definition_description),
                                               study_definition_id=study_object.id,
                                               protocol_definition_id=protocol_object.id,
                                               phase_definition_id=phase_object.id,
                                               trial_definition_id=trial_object.id)

component_definition_description =  dict(name='LastName',
                                        definition_data=dict(
                                                Instruments=[dict(
                                                        Instrument=dict(
                                                                Freetext=dict(
                                                                        BoxHeight=None,
                                                                        BoxWidth=None,
                                                                        Label="{{style|font-size: 25 px;|Last Name*}}",
                                                                        LabelPosition='left',
                                                                        Resizable=False,
                                                                        isOptional='0',
                                                                        Validation='.+')))]))

# Component addition: add the component to the trial
component_object = elicit_object.add_component(component=dict(component=component_definition_description),
                                               study_definition_id=study_object.id,
                                               protocol_definition_id=protocol_object.id,
                                               phase_definition_id=phase_object.id,
                                               trial_definition_id=trial_object.id)

component_definition_description =  dict(name='EmplID',
                                        definition_data=dict(
                                                Instruments=[dict(
                                                        Instrument=dict(
                                                                Freetext=dict(
                                                                        BoxHeight=None,
                                                                        BoxWidth=None,
                                                                        Label="{{style|font-size: 25 px;|EmplID*}}",
                                                                        LabelPosition='left',
                                                                        Resizable=False,
                                                                        isOptional='0',
                                                                        Validation='.+')))]))

# Component addition: add the component to the trial
component_object = elicit_object.add_component(component=dict(component=component_definition_description),
                                               study_definition_id=study_object.id,
                                               protocol_definition_id=protocol_object.id,
                                               phase_definition_id=phase_object.id,
                                               trial_definition_id=trial_object.id)

component_definition = dict(name='AgreeButton',
                        definition_data=dict(
                                Instruments=[dict(
                                        Instrument=dict(
                                                RadioButtonGroup=dict(
                                                        AlignForStimuli='0',
                                                        QuestionsPerRow='1',
                                                        HeaderLabel="{{style|font-size: 20 px;|Do you consent to having your data analyzed?}}",
                                                        IsOptional='0',
                                                        Items=dict(
                                                                Item=[dict(Id='yes',Label="Yes",Selected='1',Correct=True),
                                                                      dict(Id='no',Label="No",Selected='0',Correct=False)]))))]))
         
# Component addition: add the component to the trial
component_object = elicit_object.add_component(component=dict(component=component_definition),
                                               study_definition_id=study_object.id,
                                               protocol_definition_id=protocol_object.id,
                                               phase_definition_id=phase_object.id,
                                               trial_definition_id=trial_object.id)
#%% Trial 5: End of experiment page

# Trial definition
trial_definition_specification = dict(trial_definition=dict(name='End of experiment', definition_data=dict(TrialType='EOE')))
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

#trail_orders for specific users
for study_participant in study_participants:
    trial_order_specification_user = dict(trial_order=dict(sequence_data=",".join([str(trial.id) for trial in trials]),user_id=study_participant.id))
    print(trial_order_specification_user)
    
    # Trial order addition
    trial_order_object = elicit_object.add_trial_order(trial_order=trial_order_specification_user,
                                                       study_definition_id=study_object.id,
                                                       protocol_definition_id=protocol_object.id,
                                                       phase_definition_id=phase_object.id)
#trail_orders for anonymous users
for anonymous_participant in range(0,10):
    trial_id = [int(trial.id) for trial in trials]
    #shuffle(trial_id)

    trial_order_specification_anonymous = dict(trial_order=dict(sequence_data=",".join(map(str,trial_id))))
    print(trial_order_specification_anonymous)
    
    # Trial order addition
    trial_order_object = elicit_object.add_trial_order(trial_order=trial_order_specification_anonymous,
                                                       study_definition_id=study_object.id,
                                                       protocol_definition_id=protocol_object.id,
                                                       phase_definition_id=phase_object.id)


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
