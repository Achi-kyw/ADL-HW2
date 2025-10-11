python process_data.py --in_file ${3} --out_file tmp.json
python test.py --base_model_path ${1} --peft_path ${2} --test_data_path tmp.json --output_path ${4}