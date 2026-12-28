# Topik 6: Peliputan Roket Pacil

# Model 1: Model Nvidia Nemotron 3 Nano Omni
from openai import OpenAI
from IPython.display import display, Markdown

# Inisialisasi Variabel
model_names = ["nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free", "nvidia/nemotron-3-ultra-550b-a55b:free"]
API_KEY = "YOUR API KEY"

# Prompt
USER_PROMPT = """PBC (channel berita negara Pacil) ditugaskan untuk meliput peluncuran roket yang akan
mengantarkan satelit pertama Pacil ke luar angkasa. Posisi kamera PBC berada sejauh 1.2 km
dari tempat peluncuran roket. Selama roket bergerak, kamera perlu mengikuti arah pergerakan
roket sehingga sudut pengambilan video akan berubah seiring dengan semakin menjauhnya roket
dari bumi. Asumsikan roket bergerak secara vertikal dengan kecepatan 180 meter/detik ketika
sudah 900 meter di atas tempat peluncuran.
a. Seberapa cepat laju perubahan jarak antara kamera PBC dengan roket pada saat itu?
b. Seberapa cepat laju perubahan sudut elevasi kamera PBC pada saat itu?
kerjakan soal soal berikut secara terperinci dengan mengimplementasikan konsep turunan dalam menyelesaikan soal.
serta dari jawaban pertanyaan bersifat desimal yang didapat, lakukan pembulatan sampai 4
angka di belakang koma."""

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
USER_PROMPT = """PBC (channel berita negara Pacil) ditugaskan untuk meliput peluncuran roket yang akan
mengantarkan satelit pertama Pacil ke luar angkasa. Posisi kamera PBC berada sejauh 1.2 km
dari tempat peluncuran roket. Selama roket bergerak, kamera perlu mengikuti arah pergerakan
roket sehingga sudut pengambilan video akan berubah seiring dengan semakin menjauhnya roket
dari bumi. Asumsikan roket bergerak secara vertikal dengan kecepatan 180 meter/detik ketika
sudah 900 meter di atas tempat peluncuran.
a. Seberapa cepat laju perubahan jarak antara kamera PBC dengan roket pada saat itu?
b. Seberapa cepat laju perubahan sudut elevasi kamera PBC pada saat itu?
kerjakan soal soal berikut secara terperinci dengan mengimplementasikan konsep turunan dalam menyelesaikan soal.
serta dari jawaban pertanyaan bersifat desimal yang didapat, lakukan pembulatan sampai 4
angka di belakang koma."""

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