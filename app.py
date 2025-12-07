from flask import Flask, render_template, request
from translate_walikan.library_walikan import terjemahkan

# Inisialisasi aplikasi Flask
# Pastikan static_folder diatur dengan benar
app = Flask(__name__, static_folder='static') 

# --- HALAMAN BARU UNTUK SEJARAH ---
@app.route('/')
def history_page():
    """
    Rute ini sekarang menjadi halaman utama (landing page).
    Hanya menampilkan halaman sejarah.
    """
    return render_template('history.html')


# --- HALAMAN TRANSLATOR (PINDAH KE /TRANSLATE) ---
@app.route('/translate', methods=['GET', 'POST'])
def translate_page():
    """
    Rute ini sekarang khusus untuk halaman translator.
    File HTML-nya tetap index.html.
    """
    hasil_terjemahan = ""
    teks_input = ""
    selected_source = "asli"
    selected_target = "walik"
    
    if request.method == 'POST':
        teks_input = request.form['text_to_translate']
        selected_source = request.form['bahasa_sumber']
        selected_target = request.form['bahasa_tujuan']
        
        hasil_terjemahan = terjemahkan(teks_input, selected_source, selected_target)

    # Nama file tetap 'index.html'
    return render_template(
        'index.html', 
        translation_result=hasil_terjemahan,
        text_input=teks_input,
        selected_source=selected_source,
        selected_target=selected_target
    )

if __name__ == '__main__':
    app.run(debug=True)