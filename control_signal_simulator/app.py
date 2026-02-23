from flask import Flask, render_template, request
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import signal
import io
import base64

app = Flask(__name__)

def _encode_plot(fig):
    img = io.BytesIO()
    fig.savefig(img, format='png', bbox_inches='tight')
    img.seek(0)
    data = base64.b64encode(img.getvalue()).decode()
    plt.close(fig)
    return data

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        sim_type = request.form['sim_type']
        if sim_type == 'open_loop':
            sp = float(request.form['sp'])
            k = float(request.form['k'])
            tao = float(request.form['tao'])
            t_max = float(request.form['t_max'])
            t = np.linspace(0, t_max, 100)
            y = k * sp * (1 - np.exp(-t/tao))
        else:
            sp = float(request.form['sp'])
            k = float(request.form['k'])
            tao = float(request.form['tao'])
            kc = float(request.form['kc'])
            taoi = float(request.form['taoi'])
            t_max = float(request.form['t_max'])
            t = np.linspace(0, t_max, 100)
            # Closed-loop transfer function with PI controller
            # H(s) = (kc*k*(taoi*s + 1)) / (taoi*tao*s^2 + taoi*(1+kc*k)*s + kc*k)
            num = [kc * k * taoi, kc * k]
            den = [taoi * tao, taoi * (1 + kc * k), kc * k]
            system = signal.TransferFunction(num, den)
            t, y = signal.step(system, T=t)
            y = sp * y

        # Create plot
        fig = plt.figure()
        u = np.full_like(t, sp)
        plt.plot(t, u, label='Step (SP)', linewidth=1.5)
        plt.plot(t, y, label='Salida', linewidth=2)
        plt.title('Response to Step Input')
        plt.xlabel('Time (s)')
        plt.ylabel('Output')
        plt.grid()
        plt.legend()
        plt.tight_layout()
        plot_url = _encode_plot(fig)

        return render_template(
            'index.html',
            plot_url=plot_url,
            sim_type=sim_type,
            sp=request.form.get('sp', ''),
            k=request.form.get('k', ''),
            tao=request.form.get('tao', ''),
            t_max=request.form.get('t_max', ''),
            kc=request.form.get('kc', ''),
            taoi=request.form.get('taoi', ''),
        )
    return render_template('index.html', sim_type='open_loop')

if __name__ == '__main__':
    # Bind to 0.0.0.0 so containers can expose the service; read PORT from env
    port = int(os.environ.get('PORT', 5000))
    # Disable debug by default in containerized run; use env FLASK_DEBUG=1 for debugging
    debug = bool(os.environ.get('FLASK_DEBUG', ''))
    app.run(host='0.0.0.0', port=port, debug=debug)