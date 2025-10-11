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

def get_fourshot_prompt(instruction: str) -> str:
    '''Format the instruction as a prompt for LLM.'''
    return f"把這句話翻譯成白話文：彬意猶以高帝事無所成，乃謂帝曰：比聞謠雲 可憐可念屍著服，孝子不在日代哭，列管暫鳴死滅族 。>> 卞彬認為高帝不能成事，於是對他說： 最近聽到有民謠說 可憐可念屍著服，孝子不在日代哭，列管暫鳴死滅族，您可聽說過嗎？\n把這句話翻譯成文言文：惟有道榮看到他這樣渡河，旁人都說河水這樣上漲，此人竟然能夠浮過去，都非常驚訝。>> 唯道榮見其如是，傍人鹹雲水如此長，此人遂能浮過，共驚異之。\n把這句話翻譯成白話文：今秦、楚嫁子取婦，為昆弟之國；韓獻宜陽，魏效河外，趙入朝黽池，割河間以事秦。>> 如今秦、楚互通婚姻，兩國結為兄弟之邦；韓國獻宜陽給秦國，魏國獻河外給秦國，而趙國更到秦邑澠池給秦國朝貢，並且割讓河間地方給秦，紛紛成為秦的附庸國。\n把這句話翻譯成文言文：過去萇弘是周王室執掌曆數的官員，天地之氣、日月運行、風雨變化、律曆度數，萇弘他無所不知，然而他卻就是不能預見掌握自己的命運，所以最終還是死於非命，被人斬於刀下。 >> 昔者萇弘，周室之執數者也。天地之氣，日月之行，風雨之變，律曆之數，無所不通，然而不能自知，車裂而死。\n{instruction} >>"

