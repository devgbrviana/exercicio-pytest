import pytest
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys

# --- Fixture de Setup e Teardown ---
@pytest.fixture
def navegador():
    driver = webdriver.Chrome()
    # Caminho absoluto para o arquivo local
    caminho = "file://" + os.path.abspath("portal.html")
    driver.get(caminho)
    yield driver  # O teste acontece aqui
    driver.quit()  # Teardown: fecha sempre ao final

# --- Cenário de Teste 1: Formulário ---
def test_preencher_formulario(navegador):
    assert navegador.title == "Portal do Colaborador"
    
    navegador.find_element(By.ID, "nome_usuario").send_keys("Seu Nome")
    navegador.find_element(By.ID, "email").send_keys("teste@empresa.com")
    navegador.find_element(By.ID, "btn-enviar").click()
    
    msg = navegador.find_element(By.ID, "msg-sucesso")
    assert msg.is_displayed()
    assert msg.text == "Dados enviados com sucesso!"

# --- Cenário de Teste 2: Ações de Mouse ---
def test_acoes_avancadas_mouse(navegador):
    actions = ActionChains(navegador)
    
    # Duplo Clique
    btn_duplo = navegador.find_element(By.ID, "btn-duplo")
    actions.double_click(btn_duplo).perform()
    assert btn_duplo.text == "Autorizado!"
    
    # Clique Direito (Context Click)
    btn_direito = navegador.find_element(By.ID, "btn-direito")
    actions.context_click(btn_direito).perform()
    assert btn_direito.text == "Menu Aberto!"

# --- Cenário de Teste 3: Ações de Teclado ---
def test_acoes_teclado(navegador):
    textarea = navegador.find_element(By.ID, "obs")
    actions = ActionChains(navegador)
    
    # Selecionar tudo (Control + A) e apagar
    textarea.click()
    actions.key_down(Keys.CONTROL).send_keys('a').key_up(Keys.CONTROL).perform()
    actions.send_keys(Keys.BACKSPACE).perform()
    
    # Escrever novo texto
    novo_texto = "Teste automatizado finalizado."
    textarea.send_keys(novo_texto)
    
    assert textarea.get_attribute("value") == novo_texto