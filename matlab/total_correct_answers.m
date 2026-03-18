function totalCorrect = total_correct_answers(table)

% Get all variable names that start with "qid_"
qidVars = startsWith(table.Properties.VariableNames, "qid_");
% Extract only the qid columns
qidData = table{:, qidVars};
% Count how many 1's per row (correct answers)
totalCorrect = sum(qidData == 1, 2);
% Add results as a new column


end