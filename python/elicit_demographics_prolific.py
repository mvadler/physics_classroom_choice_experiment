def add_elicit_demographics(elicit_object,study_object,protocol_object,phase_object,FontSize,FontSize_options):
    def embed_elicit_fontsize(str_input,FontSize):
        str_output = "{{style|font-size: " + FontSize + "px;|" + str_input + "}}"        
        return str_output
        
    #
    # Trial 1: Demographics slide
    #
    
    # Trial definition
    trial_definition_specification = dict(trial_definition=dict(name='Demographics', definition_data=dict(TrialType='Demographics')))
    trial_object = elicit_object.add_trial_definition(trial_definition=trial_definition_specification,
                                                      study_definition_id=study_object.id,
                                                      protocol_definition_id=protocol_object.id,
                                                      phase_definition_id=phase_object.id)  
    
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
    
    component_definition_description =  dict(name='Age',
                                            definition_data=dict(
                                                    Layout=dict(Type='row'),
                                                    Instruments=[dict(
                                                            Instrument=dict(
                                                                    Freetext=dict(
                                                                            BoxHeight=None,
                                                                            BoxWidth=None,
                                                                            Label=embed_elicit_fontsize("Age",FontSize),
                                                                            LabelPosition='top',
                                                                            Resizable=False,
                                                                            Validation='^[0-9]+$')))]))
    
    # Component addition: add the component to the trial
    component_object = elicit_object.add_component(component=dict(component=component_definition_description),
                                                   study_definition_id=study_object.id,
                                                   protocol_definition_id=protocol_object.id,
                                                   phase_definition_id=phase_object.id,
                                                   trial_definition_id=trial_object.id)
    
    component_definition = dict(name='Sex',
                                definition_data=dict(
                                        Layout=dict(Type='row'),
                                        Instruments=[dict(
                                                Instrument=dict(
                                                        RadioButtonGroup=dict(
                                                                QuestionsPerRow='1',
                                                                HeaderLabel="{{center|" + embed_elicit_fontsize("Sex",FontSize) + "}}",
                                                                IsOptional='0',
                                                                Items=dict(
                                                                        Item=[dict(Id='Male',Label=embed_elicit_fontsize("Male",FontSize_options),Selected='0',Correct=None),
                                                                              dict(Id='Female',Label=embed_elicit_fontsize("Female",FontSize_options),Selected='0',Correct=None)]))))]))
                            
    component_object = elicit_object.add_component(component=dict(component=component_definition),
                                     study_definition_id=study_object.id,
                                     protocol_definition_id=protocol_object.id,
                                     phase_definition_id=phase_object.id,
                                     trial_definition_id=trial_object.id)

    
    # Define the ListSelect component for native language selection
    component_definition_description = dict(
        name='NativeLanguage',
        definition_data=dict(
            Layout=dict(Type='row'),
            Instruments=[dict(
                Instrument=dict(
                    ListSelect=dict(
                        HeaderLabel=embed_elicit_fontsize("What is your native language?", FontSize) + "{{n}}" + embed_elicit_fontsize("(Select one or specify another)", FontSize_options),
                        IsOptional=False,
                        MaxNoOfSelections="1",  # Single selection
                        MinNoOfSelections="1",
                        TextField="Other (Please specify)",
                        UserTextInput=True,
                        UserInputBox="Inside",
                        Items=dict(
                            Item=[
                                dict(Id='English', Label=embed_elicit_fontsize("English", FontSize_options), Selected='0', Correct=False),
                                dict(Id='Spanish', Label=embed_elicit_fontsize("Spanish", FontSize_options), Selected='0', Correct=False),
                                dict(Id='Chinese', Label=embed_elicit_fontsize("Mandarin / Cantonese", FontSize_options), Selected='0', Correct=False),
                                dict(Id='Bengali', Label=embed_elicit_fontsize("Bengali", FontSize_options), Selected='0', Correct=False),
                                dict(Id='HaitianCreole', Label=embed_elicit_fontsize("Haitian Creole", FontSize_options), Selected='0', Correct=False),
                                dict(Id='Russian', Label=embed_elicit_fontsize("Russian", FontSize_options), Selected='0', Correct=False),
                                dict(Id='Arabic', Label=embed_elicit_fontsize("Arabic", FontSize_options), Selected='0', Correct=False),
                                dict(Id='Korean', Label=embed_elicit_fontsize("Korean", FontSize_options), Selected='0', Correct=False),
                                dict(Id='French', Label=embed_elicit_fontsize("French", FontSize_options), Selected='0', Correct=False),
                                dict(Id='Urdu', Label=embed_elicit_fontsize("Urdu", FontSize_options), Selected='0', Correct=False),
                                dict(Id='Hindi', Label=embed_elicit_fontsize("Hindi", FontSize_options), Selected='0', Correct=False),
                                dict(Id='Punjabi', Label=embed_elicit_fontsize("Punjabi", FontSize_options), Selected='0', Correct=False),
                                dict(Id='Tagalog', Label=embed_elicit_fontsize("Tagalog", FontSize_options), Selected='0', Correct=False),
                                dict(Id='Portuguese', Label=embed_elicit_fontsize("Portuguese", FontSize_options), Selected='0', Correct=False),
                                dict(Id='Vietnamese', Label=embed_elicit_fontsize("Vietnamese", FontSize_options), Selected='0', Correct=False),
                                dict(Id='Italian', Label=embed_elicit_fontsize("Italian", FontSize_options), Selected='0', Correct=False),
                                dict(Id='Greek', Label=embed_elicit_fontsize("Greek", FontSize_options), Selected='0', Correct=False),
                                dict(Id='Polish', Label=embed_elicit_fontsize("Polish", FontSize_options), Selected='0', Correct=False),
                                dict(Id='Hebrew', Label=embed_elicit_fontsize("Hebrew", FontSize_options), Selected='0', Correct=False),
                                dict(Id='Japanese', Label=embed_elicit_fontsize("Japanese", FontSize_options), Selected='0', Correct=False),
                                dict(Id='German', Label=embed_elicit_fontsize("German", FontSize_options), Selected='0', Correct=False)
                            ]
                        )
                    )
                )
            )]
        )
    )

    
    # Component addition: add the component to the trial
    component_object = elicit_object.add_component(component=dict(component=component_definition_description),
                                                   study_definition_id=study_object.id,
                                                   protocol_definition_id=protocol_object.id,
                                                   phase_definition_id=phase_object.id,
                                                   trial_definition_id=trial_object.id)

    # Define ListSelect component for Ladder question
    component_definition = dict(
        name='Ladder',
        definition_data=dict(
            Layout=dict(Type='row'),
            Instruments=[dict(
                Instrument=dict(
                    ListSelect=dict(
                        HeaderLabel=embed_elicit_fontsize(
                            "From 1 (bottom) to 10 (top), where would you place yourself on this ladder?",
                            FontSize
                        ),
                        IsOptional='0',
                        #TextField='',
                        UserTextInput=False,
                        #UserInputBox='Outside',
                        MaxNoOfSelections="1",  # Only one primary selection
                        MinNoOfSelections="1",
                        Items=dict(
                            Item=[
                                dict(Id='10', Label=embed_elicit_fontsize("10 (Top)", FontSize_options), Selected='0'),
                                dict(Id='9', Label=embed_elicit_fontsize("9", FontSize_options), Selected='0'),
                                dict(Id='8', Label=embed_elicit_fontsize("8", FontSize_options), Selected='0'),
                                dict(Id='7', Label=embed_elicit_fontsize("7", FontSize_options), Selected='0'),
                                dict(Id='6', Label=embed_elicit_fontsize("6", FontSize_options), Selected='0'),
                                dict(Id='5', Label=embed_elicit_fontsize("5", FontSize_options), Selected='0'),
                                dict(Id='4', Label=embed_elicit_fontsize("4", FontSize_options), Selected='0'),
                                dict(Id='3', Label=embed_elicit_fontsize("3", FontSize_options), Selected='0'),
                                dict(Id='2', Label=embed_elicit_fontsize("2", FontSize_options), Selected='0'),
                                dict(Id='1', Label=embed_elicit_fontsize("1 (Bottom)", FontSize_options), Selected='0')]))))],
            Stimuli=[dict(Width='5%',
                          Label=embed_elicit_fontsize("Think of the ladder below as representing the places that people occupy in society. {{n}} "
                                                      "At the top of this ladder are the people who have more money, more education, and better jobs. {{n}} "
                                                      "At the bottom of the ladder are the people who have less money, less education, and worse jobs (jobs with less recognition) or are unemployed.",
                        FontSize),
                    Type='image',
                    URI='https://s3-us-west-1.amazonaws.com/emogifs/ladder.png'
                )
            ]
        )
    )
    
    # Add the component to the survey
    component_object = elicit_object.add_component(
        component=dict(component=component_definition),
        study_definition_id=study_object.id,
        protocol_definition_id=protocol_object.id,
        phase_definition_id=phase_object.id,
        trial_definition_id=trial_object.id
    )    
       
    # Define the ListSelect component for highest education level achieved
    component_definition_education = dict(
        name='EducationLevelSelection',
        definition_data=dict(
            Layout=dict(Type='row'),
            Instruments=[dict(
                Instrument=dict(
                    ListSelect=dict(
                        HeaderLabel=embed_elicit_fontsize("What is the highest level of education you have completed?", FontSize) + "{{n}}" + embed_elicit_fontsize("(Select one option or add your own)", FontSize_options),
                        IsOptional=False,
                        TextField='Other (please specify)',
                        UserTextInput=True,
                        UserInputBox='Inside',
                        MaxNoOfSelections="1",
                        MinNoOfSelections="1",
                        Items=dict(
                            Item=[
                                dict(Id='SomeHighSchool', Label=embed_elicit_fontsize("Some high school, no diploma", FontSize_options), Selected='0', Correct=False),
                                dict(Id='HighSchool', Label=embed_elicit_fontsize("High school diploma or equivalent (e.g., GED)", FontSize_options), Selected='0', Correct=False),
                                dict(Id='SomeCollege', Label=embed_elicit_fontsize("Some college, no degree", FontSize_options), Selected='0', Correct=False),
                                dict(Id='Associate', Label=embed_elicit_fontsize("Associate degree (AA, AS, etc.)", FontSize_options), Selected='0', Correct=False),
                                dict(Id='Bachelor', Label=embed_elicit_fontsize("Bachelor’s degree (BA, BS, etc.)", FontSize_options), Selected='0', Correct=False),
                                dict(Id='PostBacc', Label=embed_elicit_fontsize("Post-baccalaureate certificate", FontSize_options), Selected='0', Correct=False),
                                dict(Id='Master', Label=embed_elicit_fontsize("Master’s degree (MA, MS, MEd, etc.)", FontSize_options), Selected='0', Correct=False),
                                dict(Id='Professional', Label=embed_elicit_fontsize("Professional degree (e.g., MD, JD, DVM)", FontSize_options), Selected='0', Correct=False),
                                dict(Id='Doctorate', Label=embed_elicit_fontsize("Doctorate degree (PhD, EdD, etc.)", FontSize_options), Selected='0', Correct=False),
                                dict(Id='Other', Label=embed_elicit_fontsize("Other / International equivalent", FontSize_options), Selected='0', Correct=False)
                            ]
                        )
                    )
                )
            )]
        )
    )   

    # Add the component to the trial
    component_object = elicit_object.add_component(
        component=dict(component=component_definition_education),
        study_definition_id=study_object.id,
        protocol_definition_id=protocol_object.id,
        phase_definition_id=phase_object.id,
        trial_definition_id=trial_object.id
    )


    # Define the ListSelect component with specific major categories
    component_definition_description = dict(
        name='MajorSelection',
        definition_data=dict(
            Layout=dict(Type='row'),
            Instruments=[dict(
                Instrument=dict(
                    ListSelect=dict(
                        HeaderLabel=embed_elicit_fontsize("My major is in:", FontSize) + "{{n}}" + embed_elicit_fontsize("(Select all that apply or add new option)", FontSize_options),
                        IsOptional=False,
                        TextField='Other (please specify)',
                        UserTextInput=True,  # Allows students to enter a custom major
                        UserInputBox='Inside',
                        MaxNoOfSelections="1",  # Allow up to 5 selections
                        MinNoOfSelections="1",
                        Items=dict(
                            Item=[
                                dict(Id='Arts', Label=embed_elicit_fontsize("Arts & Humanities (Fine Arts, Performing Arts, Literature, Philosophy, History)", FontSize_options), Selected='0', Correct=False),
                                dict(Id='Business', Label=embed_elicit_fontsize("Business & Economics (Finance, Accounting, Marketing, Management, Economics)", FontSize_options), Selected='0', Correct=False),
                                dict(Id='Health', Label=embed_elicit_fontsize("Health Professions (Nursing, Public Health, Pre-Med, Pharmacy, Dentistry, Veterinary)", FontSize_options), Selected='0', Correct=False),
                                dict(Id='Education', Label=embed_elicit_fontsize("Education (Early Childhood, K-12, Special, Higher Education)", FontSize_options), Selected='0', Correct=False),
                                dict(Id='LifeSciences', Label=embed_elicit_fontsize("Life Sciences (Biology, Chemistry)", FontSize_options), Selected='0', Correct=False),
                                dict(Id='PhysicalSciences', Label=embed_elicit_fontsize("Physical Sciences (Physics, Mathematics, Statistics)", FontSize_options), Selected='0', Correct=False),
                                dict(Id='Engineering', Label=embed_elicit_fontsize("Engineering & Technology (Computer Science, Electrical, Mechanical, Civil, Aerospace, Environmental, Robotics, AI, Data Science)", FontSize_options), Selected='0', Correct=False),
                                dict(Id='SocialSciences', Label=embed_elicit_fontsize("Social Sciences (Psychology, Sociology, Political Science, Anthropology, International Relations, Social Work)", FontSize_options), Selected='0', Correct=False),
                                dict(Id='Law', Label=embed_elicit_fontsize("Law, Criminal Justice & Public Policy", FontSize_options), Selected='0', Correct=False),
                                dict(Id='Communications', Label=embed_elicit_fontsize("Communications & Media (Journalism, Public Relations)", FontSize_options), Selected='0', Correct=False),
                                dict(Id='Undecided', Label=embed_elicit_fontsize("Undecided / Other", FontSize_options), Selected='0', Correct=False),
                                dict(Id='Other', Label=embed_elicit_fontsize("Other", FontSize_options), Selected='0', Correct=False)
                                ]))))]))

    # Add the component to the trial
    component_object = elicit_object.add_component(
        component=dict(component=component_definition_description),
        study_definition_id=study_object.id,
        protocol_definition_id=protocol_object.id,
        phase_definition_id=phase_object.id,
        trial_definition_id=trial_object.id
    )

    component_definition = dict(
        name='Glasses',
        definition_data=dict(
            Layout=dict(Type='row'),
            Instruments=[dict(
                Instrument=dict(
                    ListSelect=dict(
                        HeaderLabel="{{style|font-size: " + FontSize + "px;|I am currently wearing...}}",
                        IsOptional=False,
                        TextField="Other (please specify)",
                        UserTextInput=False,
                        MaxNoOfSelections="1",
                        MinNoOfSelections="1",
                        Items=dict(
                            Item=[
                                dict(Id='1', Label=embed_elicit_fontsize("Glasses", FontSize_options), Selected='0', Correct=None),
                                dict(Id='2', Label=embed_elicit_fontsize("Contact lenses", FontSize_options), Selected='0', Correct=None),
                                dict(Id='3', Label=embed_elicit_fontsize("None of the above", FontSize_options), Selected='0', Correct=None)]))))]))
    
    component_object = elicit_object.add_component(
            component=dict(component=component_definition),
            study_definition_id=study_object.id,
            protocol_definition_id=protocol_object.id,
            phase_definition_id=phase_object.id,
            trial_definition_id=trial_object.id
        )

    component_definition_description = dict(
        name='Device',
        definition_data=dict(
            Layout=dict(Type='row'),
            Instruments=[dict(
                Instrument=dict(
                    ListSelect=dict(
                        HeaderLabel=embed_elicit_fontsize("I am currently using my ... for this survey", FontSize),
                        IsOptional=False,
                        TextField="Other (please specify)",
                        UserTextInput=True,
                        UserInputBox="Inside",
                        MaxNoOfSelections="1",  # Allowing users to select more than one if needed
                        MinNoOfSelections="1",
                        Items=dict(
                            Item=[
                                dict(Id='1', Label=embed_elicit_fontsize("Smartphone", FontSize_options), Selected='0', Correct=False),
                                dict(Id='2', Label=embed_elicit_fontsize("Tablet", FontSize_options), Selected='0', Correct=False),
                                dict(Id='3', Label=embed_elicit_fontsize("Laptop Computer", FontSize_options), Selected='0', Correct=False),
                                dict(Id='4', Label=embed_elicit_fontsize("Desktop Computer", FontSize_options), Selected='0', Correct=False)
                            ]
                        )
                    )
                )
            )]
        )
    )
    
    component_object = elicit_object.add_component(
        component=dict(component=component_definition_description),
        study_definition_id=study_object.id,
        protocol_definition_id=protocol_object.id,
        phase_definition_id=phase_object.id,
        trial_definition_id=trial_object.id
    )

    return trial_object,component_object;
