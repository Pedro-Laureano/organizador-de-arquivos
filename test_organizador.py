from organizador import aplicar, desfazer, planejar


def test_simula_aplica_e_desfaz(tmp_path):
    foto = tmp_path / "foto.JPG"
    foto.write_text("conteudo")

    plano = planejar(tmp_path)
    assert foto.exists()  # planejar não move nada

    aplicar(tmp_path, plano)
    destino = plano[0][1]
    assert destino.exists() and not foto.exists()
    assert "Imagens" in destino.parts

    desfazer(tmp_path)
    assert foto.read_text() == "conteudo"
