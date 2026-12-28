# Topik 4: PD Controller pada Drone

# Model 1: Model Nvidia Nemotron 3 Nano Omni
from openai import OpenAI
from IPython.display import display, Markdown

# Inisialisasi Variabel
model_names = ["nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free", "nvidia/nemotron-3-ultra-550b-a55b:free"]
API_KEY = "YOUR API KEY"

# Prompt
USER_PROMPT = """Dalam sistem kendali (control system), PD controller digunakan agar suatu sistem mengikuti nilai
target. Controller ini mempertimbangkan besar kesalahan (error) dan seberapa cepat kesalahan
tersebut berubah. Komponen pertama disebut sebagai komponen Proportional (P), sedangkan
komponen kedua disebut komponen Derivative (D). Berdasarkan kedua komponen tersebut, sinyal
kontrol suatu sistem diberikan oleh persamaan
u(t) = K_P * e(t) + K_D * \frac{de}{dt},
dengan e(t) = (nilai target) - (nilai aktual). Komponen P merespons besar kesalahan,
sedangkan komponen D membantu mengantisipasi perubahan kesalahan dan mengurangi
overshoot. Konsep ini banyak digunakan pada drone, robot, kendaraan otonom, dan sistem
mekanik.
Sebuah drone untuk pemetaan 3D harus mempertahankan ketinggian 10 meter. Ketinggian drone
pada suatu interval waktu dimodelkan oleh
h(t) = 8 + 3t - \frac{1}{2}t^2
dengan h dalam meter dan t dalam detik. Controller mengunakan
K_P = 2, K_D = 1.
Pada t = 2 detik, tentukanlah nilai-nilai berikut:
a. Ketinggian drone dan error terhadap target.
b. Laju perubahan ketinggian drone.
c. Laju perubahan error.
d. Sinyal kontrol u(2). Jelaskan bagaimana nilai dari komponen P dan D memengaruhi keputusan
controller pada saat itu.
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
USER_PROMPT = """Dalam sistem kendali (control system), PD controller digunakan agar suatu sistem mengikuti nilai
target. Controller ini mempertimbangkan besar kesalahan (error) dan seberapa cepat kesalahan
tersebut berubah. Komponen pertama disebut sebagai komponen Proportional (P), sedangkan
komponen kedua disebut komponen Derivative (D). Berdasarkan kedua komponen tersebut, sinyal
kontrol suatu sistem diberikan oleh persamaan
u(t) = K_P * e(t) + K_D * \frac{de}{dt},
dengan e(t) = (nilai target) - (nilai aktual). Komponen P merespons besar kesalahan,
sedangkan komponen D membantu mengantisipasi perubahan kesalahan dan mengurangi
overshoot. Konsep ini banyak digunakan pada drone, robot, kendaraan otonom, dan sistem
mekanik.
Sebuah drone untuk pemetaan 3D harus mempertahankan ketinggian 10 meter. Ketinggian drone
pada suatu interval waktu dimodelkan oleh
h(t) = 8 + 3t - \frac{1}{2}t^2
dengan h dalam meter dan t dalam detik. Controller mengunakan
K_P = 2, K_D = 1.
Pada t = 2 detik, tentukanlah nilai-nilai berikut:
a. Ketinggian drone dan error terhadap target.
b. Laju perubahan ketinggian drone.
c. Laju perubahan error.
d. Sinyal kontrol u(2). Jelaskan bagaimana nilai dari komponen P dan D memengaruhi keputusan
controller pada saat itu.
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