# /// script
# requires-python = ">=3.11"
# dependencies = [
#     "marimo",
#     "matplotlib",
# ]
# ///

import marimo

__generated_with = "0.26.0"
app = marimo.App(width="medium", app_title="Symulator zbiornika")


@app.cell
def _():
    import marimo as mo
    import matplotlib.pyplot as plt
    return mo, plt


@app.cell
def _(mo):
    mo.md(r"""
    # Symulator napełniania zbiornika

    Zbiornik otwarty z odpływem swobodnym:

    \[
    A \frac{dh(t)}{dt} = Q_d(t) - \beta \sqrt{h(t)}
    \]

    Rozwiązanie równania różnicowego (rekurencja), okres próbkowania \(T_p\):

    \[
    h(n+1) = \frac{T_p}{A}\left(Q_d(n) - \beta \sqrt{h(n)}\right) + h(n),
    \qquad h(0) = h_0
    \]

    Poziom ograniczony do zakresu \([h_{min}, h_{max}]\).
    """)
    return


@app.cell
def _(mo):
    A = mo.ui.slider(0.1, 5.0, step=0.1, value=1.5, label="A – pole przekroju [m²]", show_value=True, debounce=True)
    beta = mo.ui.slider(0.005, 0.1, step=0.001, value=0.035, label="β – współczynnik wypływu [m^(5/2)/s]", show_value=True, debounce=True)
    Qd = mo.ui.slider(0.0, 0.2, step=0.001, value=0.075, label="Qd – dopływ [m³/s]", show_value=True, debounce=True)
    h0 = mo.ui.slider(0.0, 10.0, step=0.1, value=0.0, label="h₀ – poziom początkowy [m]", show_value=True, debounce=True)
    h_max = mo.ui.slider(0.5, 10.0, step=0.1, value=5.0, label="h_max – wysokość zbiornika [m]", show_value=True, debounce=True)
    t_sim = mo.ui.slider(60, 7200, step=60, value=3600, label="t_sim – czas symulacji [s]", show_value=True, debounce=True)
    Tp = mo.ui.slider(0.1, 10.0, step=0.1, value=0.1, label="Tp – okres próbkowania [s]", show_value=True, debounce=True)

    mo.vstack(
        [
            mo.md("## Parametry"),
            mo.hstack([mo.vstack([A, beta, Qd]), mo.vstack([h0, h_max, t_sim, Tp])], justify="start", gap=3),
        ]
    )
    return A, Qd, Tp, beta, h0, h_max, t_sim


@app.cell
def _():
    def symuluj(A, beta, Qd, h0, h_min, h_max, t_sim, Tp):
        N = int(t_sim / Tp)
        t = [n * Tp for n in range(N + 1)]
        h = [0.0] * (N + 1)
        Qo = [0.0] * (N + 1)
        h[0] = min(max(h0, h_min), h_max)

        for n in range(N):
            Qo[n] = beta * h[n] ** 0.5
            h[n + 1] = h[n] + Tp * (Qd - Qo[n]) / A
            h[n + 1] = min(max(h[n + 1], h_min), h_max)
        Qo[N] = beta * h[N] ** 0.5

        return t, h, Qo
    return (symuluj,)


@app.cell
def _(A, Qd, Tp, beta, h0, h_max, symuluj, t_sim):
    t, h, Qo = symuluj(
        A=A.value,
        beta=beta.value,
        Qd=Qd.value,
        h0=h0.value,
        h_min=0.0,
        h_max=h_max.value,
        t_sim=t_sim.value,
        Tp=Tp.value,
    )
    h_ust = (Qd.value / beta.value) ** 2
    return Qo, h, h_ust, t


@app.cell
def _(Qd, Qo, h, h_max, h_ust, mo, t):
    przelew = h_ust > h_max.value
    mo.hstack(
        [
            mo.stat(f"{h[-1]:.3f} m", label="h na końcu symulacji"),
            mo.stat(f"{h_ust:.3f} m", label="h ustalone (Qd/β)²"),
            mo.stat(f"{Qo[-1]:.4f} m³/s", label="Qo na końcu"),
            mo.stat(f"{Qd.value:.4f} m³/s", label="Qd"),
        ],
        justify="start",
        gap=2,
    ) if not przelew else mo.vstack(
        [
            mo.callout(
                mo.md(f"Poziom ustalony **{h_ust:.2f} m** przekracza wysokość zbiornika **{h_max.value} m** – zbiornik się przelewa."),
                kind="warn",
            ),
            mo.stat(f"{h[-1]:.3f} m", label="h na końcu symulacji"),
        ]
    )
    return


@app.cell
def _(Qd, Qo, h, h_max, h_ust, plt, t):
    fig, (ax_h, ax_q) = plt.subplots(2, 1, figsize=(9, 6), sharex=True)

    ax_h.plot(t, h, label="h(t)")
    ax_h.axhline(h_max.value, color="red", linestyle="--", linewidth=1, label="h_max")
    if h_ust <= h_max.value:
        ax_h.axhline(h_ust, color="gray", linestyle=":", linewidth=1, label="h ustalone")
    ax_h.set_ylabel("h [m]")
    ax_h.grid()
    ax_h.legend(loc="lower right")

    ax_q.plot(t, [Qd.value] * len(t), label="Qd(t)")
    ax_q.plot(t, Qo, label="Qo(t)")
    ax_q.set_xlabel("t [s]")
    ax_q.set_ylabel("Q [m³/s]")
    ax_q.grid()
    ax_q.legend(loc="lower right")

    fig.tight_layout()
    fig
    return


if __name__ == "__main__":
    app.run()
