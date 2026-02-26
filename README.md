# 🌍 World Digital Clock (PyQt5)

![Demonstração do Relógio](./screenshot1.png)

Um relógio digital elegante e funcional desenvolvido em **Python** utilizando a biblioteca **PyQt5**. Este projeto
permite visualizar o horário e a data em tempo real de diversas cidades importantes ao redor do mundo, gerenciando
automaticamente fusos horários e horários de verão.

---

## 🚀 Funcionalidades

* **Horário em Tempo Real:** Atualização automática segundo a segundo.
* **Seleção de Cidades:** Menu interativo (ComboBox) para alternar entre diferentes fusos horários.
* **Exibição de Data Local:** Mostra o dia da semana e a data correspondente à cidade selecionada (evitando confusão com
  fusos de "amanhã").
* **Interface Customizada:** Estilo moderno com cores neon, fundo escuro e suporte a fontes digitais externas.

---

## 🛠️ Tecnologias Utilizadas

* **Python 3.x**
* **PyQt5:** Para a criação da interface gráfica (GUI).
* **Pytz:** Para manipulação precisa de fusos horários mundiais.
* **Datetime:** Para formatação e cálculos de datas e horas.

---

## 📋 Pré-requisitos

Antes de rodar o projeto, você precisará instalar as dependências necessárias via terminal:

```bash
pip install PyQt5 pytz
