# ADL-HW2

## Run

```
bash ./download.sh
bash ./run.sh /path/to/model-folder /path/to/adapter_checkpoint /path/to/input.json /path/to/output.json
```

bash ./run.sh Qwen/Qwen3-4B adapter_checkpoint public_test.json output.json

Note that download.sh only contains download command.

## Environment

To execute, you should create a conda environment first

```
conda create python=3.10 -n adl_hw2
conda activate adl_hw2
pip install -r requirements.txt
```

## Train


```
bash ./run.sh /path/to/model-folder /path/to/train.json /path/to/output
```

## Test Perplexity

```
python3 ppl.py --base_model_path /path/to/`Qwen/Qwen3-4B` --peft_path /path/to/adapter_checkpoint/under/your/folder  --test_data_path /path/to/input/data
```

## Output

```
python process_data.py --in_file ${3} --out_file tmp.json
python test.py --base_model_path ${1} --peft_path ${2} --test_data_path test.json --output_path ${4}
```