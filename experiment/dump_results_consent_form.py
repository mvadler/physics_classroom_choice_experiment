"""
Example for dumping the results of a study.
"""
import sys
sys.path.append("./helpers/")

import pprint
import json
import os
from datetime import datetime
from examples_base import *
from pyelicit import elicit
import pandas as pd
import elicit_helpers as elicit_helper
import numpy as np
pd.set_option('display.max_row', 10000)
pd.set_option("display.max_colwidth", 10000)

class dotdict(dict):
    """dot.notation access to dictionary attributes"""
    __getattr__ = dict.get
    __setattr__ = dict.__setitem__
    __delattr__ = dict.__delitem__

def pandasfunc(DataFrames,func,columns,params):
  DataFrames_out = DataFrames
  for ii, row in DataFrames.iterrows():
      DataFrames_out.at[ii,columns] = perform(func,DataFrames.at[ii,columns],params)      
    
  return DataFrames_out

def perform( fun, *args ):
    output = fun( *args )
    return output

#setup the pretty printer
pp = pprint.PrettyPrinter(indent=4)

pp.pprint('Starting to parse data')

#%% Main    

study_definition_id = 1068 #54

page_size = 10
base_directory_output = '../../data/recordings/Consent_form/study_id_' + str(study_definition_id) + '/'
sub_directory_output = datetime.now().strftime("%Y_%m_%d-%H_%M_%S") + "/"
directory_output = '../../data/recordings/Consent_form/study_id_' + str(study_definition_id) + '/'

if not os.path.isdir(base_directory_output):
    os.mkdir(base_directory_output)
    
if not os.path.isdir(directory_output):
    os.mkdir(directory_output)

    
#%% initialize some aggregation variables
all_trial_metaevents = []
all_trial_events = []
all_experiment_metaevents = []

args = parse_command_line_args()
elicit_object = elicit.Elicit(args)
client = elicit_object.client

# Double-check that we have the right user
user = elicit_object.assert_investigator()

#%% download all data from the study

#get the study results
study_results = elicit_object.find_study_results(study_definition_id=study_definition_id,page_size=page_size)

kUser = 1
users_completed = 0
users_completed_webcam = 0

for study_result in study_results:
    experiment_results = elicit_object.find_experiments(study_result_id=study_result.id,page_size=page_size)
  
    for experiment_result in experiment_results:
        experiment_metaevents = elicit_helper.process_experiment_metaevents(experiment_result,True,True,True)
        
        user_id = experiment_result['protocol_user']['user_id']
        user_name = experiment_result['protocol_user']['user']['username']
        
        experiment_completed_at = str(elicit_helper.swagger_to_datetime(experiment_metaevents['completed_at']))
        experiment_started_at = str(elicit_helper.swagger_to_datetime(experiment_metaevents['started_at']))
        
        print("%d: user_id=%d, experiment_id=%d, started at=%s, completed at=%s" % (kUser,user_id,experiment_metaevents['experiment_id'],experiment_started_at,experiment_completed_at))        
 
        protocol_user_id = experiment_result['protocol_user_id']
        
        print("Searching for trial results...", end='')
       
        #get all meta events
        trial_results = elicit_object.find_trial_results(study_result_id=study_result.id, experiment_id=experiment_result.id,page_size=page_size)
        print("found %d results" % (len(trial_results)))
        
        #append trial data meta on the experiment meta events 
        experiment_metaevents['trial_events'] = len(trial_results)
          
        print("Retrieving trial data", end='')
        
        #process meta events on all trials
        for trial_result in trial_results:      
            
            #meta events
            trial_metaevents = elicit_helper.process_trial_metaevents(trial_result,user_id)
            all_trial_metaevents += [trial_metaevents]
                        
            #get all trial events 
            trial_events = elicit_object.find_data_points(study_result_id=study_result.id,
                                          trial_definition_id=trial_result.trial_definition_id,
                                          protocol_user_id=protocol_user_id,
                                          page_size=50)

            for trial_event in trial_events: 
                trial_name = trial_metaevents['trial_name']
                trial_type = trial_metaevents['trial_type']
                trial_events_parsed = elicit_helper.process_trial_events(elicit_object,trial_event,user_id,trial_name,trial_type)
                all_trial_events += [trial_events_parsed]
            print('.',end='')
        print('done')
                
        #handle stage level data        
        print("Searching for stage results...", end='')
        stage_results = elicit_object.find_stages(study_result_id=study_result.id, experiment_id=experiment_result.id,page_size=page_size)
        print("done")
        
        #append to global lists
        all_experiment_metaevents += [experiment_metaevents]
        kUser = kUser+1

    if experiment_completed_at!='':
       users_completed = users_completed+1

#%% post process data
#convert to pandas (inefficient, but it works)
all_trial_metaevents = pd.DataFrame.from_dict(all_trial_metaevents)        
all_trial_events = pd.DataFrame.from_dict(all_trial_events)
all_experiment_metaevents = pd.DataFrame.from_dict(all_experiment_metaevents)

#% drop duplicate events
all_trial_metaevents = all_trial_metaevents.drop_duplicates()
all_trial_events = all_trial_events.drop_duplicates()
all_experiment_metaevents = all_experiment_metaevents.drop_duplicates()


#%%handle question answers
print("Converting question/answers...", end='')
question_rendering = elicit_helper.parse_render(elicit_object,all_trial_events.loc[(all_trial_events['trial_type'] == 'Consent form') & (all_trial_events['point_type'] == 'Render')])

consent_form_answers = all_trial_events.loc[(all_trial_events['trial_type'] == 'Consent form') & (all_trial_events['point_type'] == 'State')]

consent_form_answers_transposed = elicit_helper.transpose_answers(consent_form_answers,'component_name','user_id',['datetime','user_id','study_id','protocol_id'])

consent_form_metaevents = all_trial_metaevents.loc[(all_trial_metaevents['trial_type']=='Consent form')]

print('done')


#%% write all results to csv

all_trial_metaevents.to_csv((directory_output + 'trial_meta_events.csv'),index=False)
all_experiment_metaevents.to_csv((directory_output + 'experiment_meta_events.csv'),index=False)
all_trial_events.to_csv((directory_output + 'trial_events.csv'),index=False)

consent_form_metaevents.to_csv((directory_output + 'consent_form_metaevents.csv'),index=False)

consent_form_answers.to_csv((directory_output + 'consent_form_answers.csv'),index=False)

consent_form_answers_transposed.to_csv((directory_output + 'consent_form_answers_transposed.csv'),index=False)

