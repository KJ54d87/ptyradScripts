def human_written_update_yaml(in_file, out_file, params):
    doc = ""
    with open(in_file) as f:
        for line in f:
            words = line.split()
            if len(words):
                print(words[0])
            if len(words) and words[0] in params.keys():
                #print(words)
                words[2] = params[words[0]] + ","
                #print(words)
            
            doc = doc + " ".join(words) + "\n"

    with open(out_file, "w") as f:
        f.write(doc)
