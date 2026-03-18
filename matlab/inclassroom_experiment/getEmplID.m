function emplid = getEmplID(user_id, T_user)
    % getEmplID - Get EMPLID from T_user table using user_id
    %
    % INPUTS:
    %   user_id - numeric or string ID of the user
    %   T_user  - table with columns 'user_id', 'render_label', 'value'
    %
    % OUTPUT:
    %   emplid  - EMPLID value as string (or '' if not found)

    % Convert user_id to string for consistent comparison
    user_id = string(user_id);

    % Filter rows where render_label = ['EmplID'] AND user_id matches
    idx = (string(T_user.user_id) == user_id) & ...
          (string(T_user.render_label) == "['EmplID']");

    if any(idx)
        emplid = string(T_user.value(idx));
    else
        emplid = ""; % return empty if not found
    end
end
