# Topik 8: Dosis Obat

# Model 1: Model Nvidia Nemotron 3 Nano Omni
from openai import OpenAI
from IPython.display import display, Markdown

# Inisialisasi Variabel
model_names = ["nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free", "nvidia/nemotron-3-ultra-550b-a55b:free"]
API_KEY = "YOUR API KEY"

# Prompt
USER_PROMPT = """Reaksi tubuh terhadap dosis obat, yang dinotasikan R, terkadang dapat direpresentasikan oleh
persamaan berbentuk: \frac{R}{M^2} = \frac{C}{2} - \frac{M}{3}
di mana C adalah konstanta positif dan M adalah jumlah obat yang diserap dalam darah. Tentukan
jumlah obat di mana tubuh paling sensitif."""

client = OpenAI(
  base_url="https://openrouter.ai/api/v1",
  api_key=API_KEY
)

completion = client.chat.completions.create(
  model="nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free",
  messages=[
    {
      "role": "user",
      "content": USER_PROMPT
    }
  ],
  temperature=0
)

# Render Latex
raw_output = completion.choices[0].message.content

clean_output = raw_output.replace("\\[", "$$").replace("\\]", "$$")
clean_output = clean_output.replace("\\(", "$").replace("\\)", "$")

display(Markdown(clean_output))


# Model 2: Model Nvidia Nemotron 3 Ultra
from openai import OpenAI
from IPython.display import display, Markdown

# Inisialisasi Variabel
model_names = ["nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free", "nvidia/nemotron-3-ultra-550b-a55b:free"]
API_KEY = "YOUR API KEY"

# Prompt
USER_PROMPT = """Reaksi tubuh terhadap dosis obat, yang dinotasikan R, terkadang dapat direpresentasikan oleh
persamaan berbentuk: \frac{R}{M^2} = \frac{C}{2} - \frac{M}{3}
di mana C adalah konstanta positif dan M adalah jumlah obat yang diserap dalam darah. Tentukan
jumlah obat di mana tubuh paling sensitif."""

client = OpenAI(
  base_url="https://openrouter.ai/api/v1",
  api_key=API_KEY
)

completion = client.chat.completions.create(
  model="nvidia/nemotron-3-ultra-550b-a55b:free",
  messages=[
    {
      "role": "user",
      "content": USER_PROMPT
    }
  ],
  temperature=0
)

# Render Latex
raw_output = completion.choices[0].message.content

clean_output = raw_output.replace("\\[", "$$").replace("\\]", "$$")
clean_output = clean_output.replace("\\(", "$").replace("\\)", "$")

display(Markdown(clean_output))