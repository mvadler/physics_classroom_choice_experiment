function val = read_ndjson(fname)

    line_count_error = 0;

    fid = fopen(fname);
    if fid == -1
        error('Could not open file: %s', fname);
    end

    line_idx = 1;
    while true
        tline = fgetl(fid);
        if ~ischar(tline)
            break;
        end
        try
            val(line_idx) = jsondecode(tline);
            line_idx = line_idx + 1;
        catch
            line_count_error = line_count_error + 1;
        end
    end
    fclose(fid);

    if line_count_error > 0
        fprintf('Errors decoding JSON lines: %d\n', line_count_error);
    end
end
