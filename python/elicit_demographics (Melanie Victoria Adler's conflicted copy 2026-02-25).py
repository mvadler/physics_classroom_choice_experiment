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

    component_definition_description =  dict(name='EmplID',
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
    
   
    return trial_object,component_object;
