from transformers import BitsAndBytesConfig
import torch


def get_prompt(instruction: str) -> str:
    '''Format the instruction as a prompt for LLM.'''
    return f"把這句話翻譯成白話文：彬意猶以高帝事無所成，乃謂帝曰：比聞謠雲 可憐可念屍著服，孝子不在日代哭，列管暫鳴死滅族 。>> 卞彬認為高帝不能成事，於是對他說： 最近聽到有民謠說 可憐可念屍著服，孝子不在日代哭，列管暫鳴死滅族，您可聽說過嗎？\n把這句話翻譯成文言文：惟有道榮看到他這樣渡河，旁人都說河水這樣上漲，此人竟然能夠浮過去，都非常驚訝。>> 唯道榮見其如是，傍人鹹雲水如此長，此人遂能浮過，共驚異之。\n{instruction} >>"

def get_bnb_config() -> BitsAndBytesConfig:
    '''Get the BitsAndBytesConfig.'''
    bnb_config = BitsAndBytesConfig(
        load_in_4bit=True,
        load_in_8bit=False,
        llm_int8_threshold=6.0,
        llm_int8_has_fp16_weight=False,
        bnb_4bit_compute_dtype=torch.bfloat16,
        bnb_4bit_use_double_quant=True,
        bnb_4bit_quant_type='nf4',
    )
    return bnb_config

def get_zeroshot_prompt(instruction: str) -> str:
    '''Format the instruction as a prompt for LLM.'''
    return f"你是人工智慧助理，以下是用戶和人工智能助理之間的對話。你要對用戶的問題提供有用、安全、詳細和禮貌的回答。USER: {instruction} ASSISTANT:"

