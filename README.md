# Algoritmo Two Sum em Python

Implementação da solução otimizada para o clássico problema **Two Sum** utilizando **Hash Map** (dicionário Python), reduzindo a complexidade de tempo de `O(n²)` para `O(n)`.

## Como funciona

A função `two_sum(nums, target)` percorre a lista uma única vez, armazenando cada número já visitado e seu índice em um dicionário (`vistos`). A cada iteração, calcula o complemento necessário (`target - num`) e verifica em tempo constante `O(1)` se ele já foi encontrado.

- **Complexidade de tempo:** `O(n)`
- **Complexidade de espaço:** `O(n)`

## Como executar

```bash
python two_sum.py
```
