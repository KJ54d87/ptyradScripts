from itertools import combinations
from modify_yaml import human_written_update_yaml
from auto_run import run_params

def combos(changes : dict[str : str]):
    for r in range(1, len(changes)+1):
        for choice in combinations(changes.keys(), r):
            changes_to_make = {c : changes[c] for c in choice}
            changes_to_make["'output_dir'"] =  f"\"/home/trigger/Documents/ptychography_data/output/correctParams/auto/{str(choice)[1:-1].replace("\"","").replace(",", "").replace("'","").replace(" ","__")}\""
            generated_file_name = f"{str(choice)[1:-1].replace("\"","").replace(",", "").replace("'","").replace(" ","__")}.yml"
            print(f"\"/home/trigger/Documents/ptychography_data/output/correctParams/{str(choice)[1:-1].replace("\"","").replace(",", "").replace("'","").replace(" ","__")}\"")
        #update_yaml_with_comments("based_off_tBL_WSe2_reconstruct.yml", "temp.yml", changes)
            human_written_update_yaml("base.yml", generated_file_name, changes_to_make)

        #run_params(generated_file_name)
    

choices = {
    "'tilt_params'" : "{'tilt_type':'all', 'init_tilts':[[1.5,1.0]]}",
    "'BATCH_SIZE'" : "{'size': 16,'grad_accumulation': 1}",
    "'objp'" : "{'start_iter':1,'lr':1.0e-4,'end_iter':null}"
}

combos(choices)