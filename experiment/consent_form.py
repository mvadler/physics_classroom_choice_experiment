def add_consent_form_cuny(elicit_object,study_object,protocol_object,phase_object):

#
# Trial 1: Welcome slide
#
# Trial definition
    trial_definition_specification = dict(trial_definition=dict(name='Consent form', definition_data=dict(TrialType='Consent form')))
    
    trial_object = elicit_object.add_trial_definition(trial_definition=trial_definition_specification,
                                                      study_definition_id=study_object.id,
                                                      protocol_definition_id=protocol_object.id,
                                                      phase_definition_id=phase_object.id)    
    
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
    
    component_definition = dict(name='AgreeButton',
                            definition_data=dict(
                                    Instruments=[dict(
                                            Instrument=dict(
                                                    RadioButtonGroup=dict(
                                                            AlignForStimuli='0',
                                                            QuestionsPerRow='1',
                                                            HeaderLabel="{{center|{{style|font-size: 20 px;|Do you agree on having your data analyzed?}}}}",
                                                            IsOptional='1',
                                                            Items=dict(
                                                                    Item=[dict(Id='yes',Label="Yes",Selected='1',Correct=True),
                                                                          dict(Id='no',Label="No",Selected='0',Correct=False)]))))]))
             
    # Component addition: add the component to the trial
    component_object = elicit_object.add_component(component=dict(component=component_definition),
                                                   study_definition_id=study_object.id,
                                                   protocol_definition_id=protocol_object.id,
                                                   phase_definition_id=phase_object.id,
                                                   trial_definition_id=trial_object.id)
    
    # Component definition: Text Block
    component_definition_description = dict(name='TextBlock',
                                            definition_data=dict(
                                                Instruments=[dict(
                                                    Instrument=dict(
                                                        TextBlock=dict(
                                                            Text=("{{left|{{b|THE CITY UNIVERSITY OF NEW YORK}}{{n}}" + 
                                                                  "{{i|The City College of New York}}{{n}}" + 
                                                                  "{{i|Department of Biomedical Engineering}}}}{{n}}" + 
                                                                  "{{n}}" + 
                                                                  "{{left|{{b|INTERNET BASED INFORMED CONSENT}}}}{{n}}" + 
                                                                  "{{n}}" + 
                                                                  "{{left|Title of Research Study: Online videos as supporting material effect{{n}}" + 
                                                                  "Principle Investigator: Lucas C. Parra, Ph.D.{{n}}" + 
                                                                  "Professor of Biomedical Engineering}}{{n}}" + 
                                                                  "{{left|You are being asked to voluntarily participate in this research study, being a healthy adult who can clearly read and understand the following instructions and explanations. You are invited to participate because you are currently taking a college-level class in either science, technology, engineering or math (STEM). }}{{n}}"+
                                                                  "{{left|{{b|{{u|Purpose:}}}}}}{{n}}" + 
                                                                  "{{left|The purpose of this research study is to investigate the effect of online supporting material. In particular, we are interested in how effective it is to watch online videos at home to better understand difficult STEM topics.{{n}} " + 
                                                                  "If you agree to participate, we will ask you to do the following:}}{{n}}"+
                                                                  "{{left|{{b|{{u|Procedures:}}}}}}{{n}}" + 
                                                                  "{{left|   - Before the experiment starts, we will ask questions about yourself (age, gender, etc.).}}{{n}}" +
                                                                  "{{left|   - There may be a short task asking you to recall a sequence of digits.}}{{n}}" +
                                                                  "{{left|   - You may be asked to answer some demographic and motivational questions.}}{{n}}" +                                                              
                                                                  "{{left|   - You will be asked to search for short video clips related to the class material and watch them, and report video title and video link.{{n}}}}{{n}}" + 
                                                                  "{{left|   - The experiment is estimated to take approximately 10-20 min for every assignment (each lab will have one assignment).{{n}}}}{{n}}" + 
                                                                  "{{left|   - If you decide not to participate, you will receive a different assignment with comparable time commitment.}}{{n}}"+
                                                                  "{{left|   - You will be asked to answer a test quiz before starting the lab instructions.}}{{n}}"+
                                                                  "{{left|   - Your midterm and final exams will be analyzed for this study at the end of the semester.}}{{n}}"+
                                                                  "{{left|   - Submitted assignments will be required for completion of the lab course, in addition to customary assignment such as lab report. }}{{n}}"+
                                                                  "{{left|{{b|{{u|Potential Risks or Discomforts:}}}}}}{{n}}" + 
                                                                  "{{left|There are only minimal risks involved in the participation of this study. Your participation in this study has no effect on how the class will be taught or graded. Your identity will be encrypted, we will store your data under another identification number, but there is a theoretical risk that this information will be accidentally disclosed. All information will be kept without linking it to your identity and analysis will be completed after final grades have been determined. We won’t share any personal identifying information or exam scores and grades. Nevertheless, there is a minimal risk of breach of confidentiality in the exam information. A potential benefit of this study is that the videos will help you perform better in class.}}{{n}}"+
                                                                  "{{left|{{b|{{u|Data recorded:}}}}}}{{n}}" + 
                                                                  "{{left|During the experiment we will record your scores as usual. We will store all answers to questions, but there will be no information linking your answers to your person. We will make our best efforts to maintain confidentiality of any information that is collected during this research study. Any information from individual participants will not be disclosed unless required by law.}}{{n}}" +
                                                                  "{{left|{{b|{{u|Participants’ Rights:}}}}}}{{n}}" + 
                                                                  "{{left|   - Your participation in this research study is entirely voluntary. If you decide not to participate, there will be no penalty to you, and you will not lose any benefits to which you are otherwise entitled.}}{{n}} " +
                                                                  "{{left|   - If you decide not to participate, you will receive physics exercise assignments prepared by the professor.}}{{n}}" +
                                                                  "{{left|   - You can decide to withdraw your consent and stop participating in the research at any time, without any penalty.}}{{n}}" +
                                                                  "{{left|   - Your participation in this study will have no effect on grading of the course. {{n}}}}{{n}}" + 
                                                                  "{{left|{{b|{{u|Questions, Comments or Concerns:}}}}}}{{n}}" + 
                                                                  "{{left|Your participation in this research is voluntary. If you have any questions, you can contact {{n}}" +
                                                                  "Prof. Lucas Parra at parra@ccny.cuny.edu or (212) 650-7211. If you have any questions about your rights as a research participant {{n}}" +
                                                                  "or if you would like to talk to someone other than the researchers, you can contact CUNY Research Compliance Administrator {{n}}" +
                                                                  "at 646-664-8918 or HRPP@cuny.edu. {{n}}{{n}}"
                                                                  ))))]))
    
    # Component addition: add the component to the trial
    component_object = elicit_object.add_component(component=dict(component=component_definition_description),
                                                   study_definition_id=study_object.id,
                                                   protocol_definition_id=protocol_object.id,
                                                   phase_definition_id=phase_object.id,
                                                   trial_definition_id=trial_object.id)

    return trial_object, component_object;