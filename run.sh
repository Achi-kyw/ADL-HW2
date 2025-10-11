python process_data.py --in_file ${3} --out_file new_test.json
python test.py --base_model_path ${1} --peft_path ${2} --test_data_path new_test.json --output_path ${4}