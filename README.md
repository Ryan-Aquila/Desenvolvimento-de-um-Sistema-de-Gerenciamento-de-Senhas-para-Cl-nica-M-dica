# Sistema de Gerenciamento de Senhas — Clínica Médica

Projeto acadêmico de Estrutura de Dados II — UDF.

## Divisão prevista pelo grupo

- Rhuann Pabllo: administrador, cadastros e paciente.
- Ryan Áquila: especialista, atendimentos e menu principal.
- Matheus Carvalho: filas FIFO e árvore de prioridade.
- João Victor Lima: tempo médio e previsão de espera.

Esta é uma versão-base integrada para revisão e testes dos integrantes.

## Executar no Windows / VS Code

Extraia o ZIP, abra a pasta `clinica_medica` no VS Code e execute:

```bash
python main.py
```

Se o comando não funcionar, tente `py main.py`. Use Python 3 com Tkinter.
Não são necessários pacotes externos. O SQLite cria `clinica.db` automaticamente.

Administrador: usuário `admin`, senha `admin123`.

## Teste rápido

1. Acesse o administrador e crie Sala 01.
2. Vincule Clínica Geral à Sala 01.
3. Cadastre Carlos, usuário carlos, senha 1234, Sala 01 e Clínica Geral.
4. Na área paciente, gere N001 (normal), P001 (gestante), P002 (idoso 80+),
   N002 (normal), P003 (idoso 80+).
5. Entre como especialista carlos / 1234.
6. A ordem esperada é P002, P003, P001, N001, N002.
7. Chame, finalize e consulte as senhas na área paciente.
8. Teste chamar com fila vazia, finalizar sem atendimento e campos vazios.

## Estruturas de dados

Cada especialidade tem uma fila lógica independente. `prioridades.py` reconstrói
uma árvore binária heap mínimo com as categorias presentes, e usa `deque` para
cada categoria FIFO. O menor número de prioridade está na raiz. A chamada real,
a visualização e a estimativa usam a mesma estrutura.

Ordem: idosos 80+, demais idosos, PCD, gestantes, pessoas com criança de colo,
normal. Uma chegada prioritária pode ultrapassar pacientes de menor prioridade,
mas não interrompe uma consulta já iniciada. A regra pode causar espera longa
para pacientes normais. Trata-se da regra acadêmica fornecida, não de orientação
para triagem clínica real.

N e P têm sequências próprias dentro de cada especialidade. A categoria
preferencial não reinicia a sequência P.

## Espera e dados

A média é inicialmente 30 minutos por especialista. Após consultas concluídas,
a média usa as durações registradas (saída menos entrada em minutos).
A previsão simula a ordem da fila e a disponibilidade de todos os especialistas
da especialidade. A sala indicada antes da chamada é uma previsão; o consultório
definitivo depende de quem chama a senha. A consulta permite atualizar a previsão.

A tabela de atendimentos guarda consultório, entrada, saída, duração e identificador
do especialista, necessário para calcular médias individuais.
O sistema é local, não sincroniza dados entre computadores e foi pensado para
demonstração. As senhas são simples e armazenadas em texto; não utilize dados reais.

## Arquivos

- main.py: menu principal.
- administrador.py, cadastros.py: área administrativa.
- paciente.py: emissão e consulta.
- especialista.py, atendimentos.py: painel, emissão e controle de consultas.
- prioridades.py: heap mínimo e FIFO.
- tempo_espera.py: cálculo de duração, média e previsão.
- banco.py: tabelas e acesso ao SQLite.
- interface.py: elementos comuns das telas.
- teste_sistema.py: testes automatizados com banco temporário.

Execute `python teste_sistema.py` para validar as funções principais.

## Entrega

Antes de entregar: revisar e testar as telas, adicionar capturas reais nesta seção,
fazer pelo menos cinco commits significativos durante o desenvolvimento/revisão e
gravar vídeo de 5 a 10 minutos. Confirmar com a professora a autorização de quatro
integrantes, pois o enunciado indica até três. Cada pessoa deve revisar e entender
sua parte. A assistência de IA foi usada na elaboração da versão-base.
