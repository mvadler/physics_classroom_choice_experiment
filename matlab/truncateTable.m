function tblOut = truncateTable(tbl, T)
    % Some tables are longer → truncate
    if height(tbl) >= T
        tblOut = tbl(1:T, :);
    else
        % Pad with NaN if too short
        pad = array2table(NaN(T - height(tbl), width(tbl)), ...
            'VariableNames', tbl.Properties.VariableNames);
        tblOut = [tbl; pad];
    end
end
