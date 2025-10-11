python process_data.py --in_file ${2} --out_file new_test.json
python train.py --model_name_or_path ${1} --dataset new_test.json --output_dir ${3}