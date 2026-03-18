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
from consent_form import add_classroom_consent_form_cuny

from pyelicit.command_line import parse_command_line_args
from pyelicit import elicit

sys.path.append(r"D:\City College Dropbox\Melanie Victoria Adler\Personal\Education_Grant\PhysicsMaterial\Fall2025experimentRichard\code\python")

#%% PARAMETERS

study_title = 'Consent Form'

study_description = """In this survey you'll be given the consent form to read and you will choose if you want to have your data analyzed in order to improve the Physics 203 course."""

study_instructions = 'Once you click on participate, you will be given the consent form. We will then ask you some questions about you, mainly your EmplID. After that, please read the consent form carefully.'

study_summary = 'Physics videos and learning'

study_introduction = ( ""
)
      

#%%

##
## MAIN
##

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
                        redirect_close_on_url= "https://www.google.com/",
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


component_definition_description =  dict(name='EmplID',
                                 definition_data=dict(
                                                 Layout=dict(Type='column',
                                                             ColumnWidthPercent=['30', '70']),
                                                 Instruments=[dict(
                                                         Instrument=dict(
                                                                Freetext=dict(
                                                                        BoxHeight=None,
                                                                        BoxWidth=None,
                                                                        Label="Please enter your EmplID",
                                                                        LabelPosition='left',
                                                                        Resizable=None,
                                                                        Validation='^[0-9]+$')))],
                                                 Stimuli=[]))

# Component addition: add the component to the trial
component_object = elicit_object.add_component(component=dict(component=component_definition_description),
                                               study_definition_id=study_object.id,
                                               protocol_definition_id=protocol_object.id,
                                               phase_definition_id=phase_object.id,
                                               trial_definition_id=trial_object.id)

# Text Block component
consent_text_1 = (
    "{{left|{{b|THE CITY UNIVERSITY OF NEW YORK}}}}{{n}}"
    "{{left|{{i|The City College of New York}}}}{{n}}"
    "{{left|{{i|Department of Biomedical Engineering}}}}{{n}}{{n}}"
    "{{left|{{b|INTERNET BASED INFORMED CONSENT}}}}{{n}}{{n}}"
    "{{left|{{b|Title of Research Study:}} The role of attention in video-based learning (Classrooms)}}{{n}}"
    "{{left|{{b|Principal Investigator:}} Lucas C. Parra, Ph.D.}}{{n}}"
    "{{left|Professor of Biomedical Engineering}}{{n}}{{n}}"
    "{{left|You are being asked to voluntarily participate in this research study, being a CUNY student who can clearly read and understand the following instructions and explanations. "
    "You are invited to participate because you are currently registered in either Phys 203, 204, 207 or 208.}}{{n}}{{n}}"

    "{{left|{{b|Purpose:}}}}{{n}}"
    "{{left|The purpose of this research study is to investigate the effect of online supporting material. In particular, we are interested in how effective it is to watch online videos at home to better understand difficult STEM topics.}}{{n}}"
    "{{left|If you agree to participate, we will ask you to do the following procedures, and the data collected from these procedures will be analyzed.}}{{n}}"
    "{{left|If you choose not to participate, you will still be asked to do the procedures below, however your data will not be analyzed and will be deleted upon the end of the semester.}}{{n}}{{n}}"

    "{{left|{{b|Procedures:}}}}{{n}}"
    "{{left|• Before the experiment starts, we will ask questions about yourself (age, gender, etc.).}}{{n}}"
    "{{left|• Your eye or face movements may be captured by your webcam. We will not store any pictures or videos of you, we will only record where on the screen you are looking. To this end you will carry out a short calibration procedure.}}{{n}}"
    "{{left|• Your mouse and keyboard movements may be tracked during the assignment to assess focus and task engagement.}}{{n}}"
    "{{left|• You may also be asked to complete a short memory task (e.g., recalling sequences of numbers, called digit span), and answer surveys about your motivation (motivational questionnaire) and how challenging the task felt (cognitive load).}}{{n}}"
    "{{left|• You will be asked to watch a short video clip related to the class material. You will be assigned to either an intervention task A or B, such as watching a video or searching for a video.}}{{n}}"
    "{{left|• We may ask you questions about your experience using some tools for education and a quiz testing your understanding of the material (topic-related multiple-choice quiz).}}{{n}}"
    "{{left|• The experiment is estimated to take approximately 10-20 min for every assignment (each lab will have one assignment).}}{{n}}"
    "{{left|• Submitted assignments will be required for completion of the lab course, in addition to customary assignment such as lab report.}}{{n}}"
    "{{left|If you agree to participate, you will also consent to the instructor sharing your current GPA, course midterm and course final scores with the research assistant.}}{{n}}"
    "{{left|Your instructor will not know whether you choose to participate in the research, and your grade will not be affected in any way.}}{{n}}{{n}}"

    "{{left|{{b|Potential Risks and Benefits:}}}}{{n}}"
    "{{left|Because your webcam, mouse, and keyboard may be used to track your attention, there is a minimal risk of discomfort or privacy concerns. "
    "No recordings or identifying data will be stored, and all data will be anonymized and identifiers will be deleted at the end of the semester. "
    "Your participation in this study has no effect on how the class will be taught or graded. "
    "Your identity will be encrypted, we will store your data under another identification number, but there is a theoretical risk that this information will be accidentally disclosed. "
    "All information will be kept without linking it to your identity and analysis will be completed after final grades have been determined. "
    "We won’t share any personal identifying information or exam scores and grades with anyone else other than the research assistant. "
    "Nevertheless, there is a minimal risk of breach of confidentiality in the exam information. "
    "Moreover, all identifiable data will be deleted at the end of the semester. "
    "A potential benefit of this study is that the videos will help you perform better in class.}}{{n}}{{n}}"

    "{{left|{{b|Participants’ Rights:}}}}{{n}}"
    "{{left|• Participation in the research component of this study is entirely voluntary. You may choose not to participate in the analysis of your data without penalty or loss of any benefits you are otherwise entitled to.}}{{n}}"
    "{{left|• The instructional activities and assignments, including exercises and classroom procedures, are part of the regular course requirements and will be completed by all students regardless of research participation.}}{{n}}"
    "{{left|• If you choose not to participate in the research, your data will not be included in the study, but you will still complete the same class assignments as other students.}}{{n}}"
    "{{left|• You may withdraw your consent and opt out of data analysis at any time, without penalty. To do so, please contact the research assistant at madler@ccny.cuny.edu.}}{{n}}"
    "{{left|• Your participation in this study will have no effect on grading of the course.}}{{n}}{{n}}"

    "{{left|{{b|Future Use:}}}}{{n}}"
    "{{left|We might use the information collected from you as part of this study for future research by the researchers of this study and by other researchers. "
    "Your information will have a code instead of your name or other information that could identify you. "
    "You will be asked later in this form about your choice of whether or not to allow this future use.}}{{n}}{{n}}"

    "{{left|{{b|Participant Choice for Future Use of Information:}}}}{{n}}"

    
)


consent_text_2 = (
     "{{left|{{b|Questions, Comments or Concerns:}}}}{{n}}"
     "{{left|Your participation in this research is voluntary. If you have any questions, you can contact the Research Assistant Melanie Adler at madler@ccny.cuny.edu or Prof. Lucas Parra at parra@ccny.cuny.edu or 212-650-7211. "
     "If you have any questions about your rights as a research participant or if you would like to talk to someone other than the researchers, you can contact CUNY Research Compliance Administrator at 646-664-8918 or HRPP@cuny.edu.}}{{n}}{{n}}"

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
                                                    Header=dict(HeaderLabel='{{center|Thank you for your submission.}}')))]))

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
        trial_eoe_id = get_trial_id(trials_eoe)

        # 2. Concatenate full sequence of trials
        trial_id = trials_id + trial_eoe_id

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
