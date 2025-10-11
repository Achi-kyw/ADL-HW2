# ADL-HW2

## Run

```
bash ./download.sh
bash ./run.sh /path/to/context.json /path/to/test.json /path/to/pred/prediction.csv
```

Note that download.sh does not include the unzip command due to the limitation of homework. You should unzip the file by yourself if you do not execute run.sh.

## Environment

To execute, you should create a conda environment first

```
conda create python=3.10 -n adl_hw2
conda activate adl_hw2
pip install -r requirements.txt
```

## Train

Before training, you should process data to make the instruction unified

```
python process_data.py
```
Then, you should have `context.json`, `valid.json`, `train.json`, `test.json`, `valid_span.json`, `train_span.json`

You can setup your own configuration if needed

```
python paragraph.py --output_dir paragraph_lert
python span.py --output_dir span_lert
```

## Test Perplexity

```
python ppl.py --base_model_path ${1} --peft_path ${2} --test_data_path tmp.json
```

## Output

```
python process_data.py --in_file ${3} --out_file tmp.json
python test.py --base_model_path ${1} --peft_path ${2} --test_data_path test.json --output_path ${4}
```