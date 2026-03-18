# -*- coding: utf-8 -*-
"""
Created on Tue Jul 29 16:46:01 2025

@author: Melanie Adler
"""

def add_classroom_consent_form_cuny(elicit_object, study_object, protocol_object, phase_object):

    # Trial 1: Consent Form Slide
    trial_definition_specification = dict(
        trial_definition=dict(
            name='Consent form',
            definition_data=dict(TrialType='Consent form')
        )
    )

    trial_object = elicit_object.add_trial_definition(
        trial_definition=trial_definition_specification,
        study_definition_id=study_object.id,
        protocol_definition_id=protocol_object.id,
        phase_definition_id=phase_object.id
    )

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
     
         "{{left|{{b|Agreement to Participate:}}}}{{n}}"
         "{{left|If you agree to participate in this research study, click \"I AGREE\" below. A copy of this consent form will be e-mailed to you for your records.}}{{n}}"
         "{{left|Your agreement indicates that:}}{{n}}"
         "{{left|• You have read this form}}{{n}}"
         "{{left|• You have had your questions answered}}{{n}}"
         "{{left|• You voluntarily agree to take part in this research study}}"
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
    


    return trial_object, component_object
