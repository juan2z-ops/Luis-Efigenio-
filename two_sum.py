from typing import List

def two_sum(nums: List[int], target: int) -> List[int]:
    visto = {}
    
    for i, num in enumerate(nums):
        complemento = target - num
        
        if complemento in visto:
            return [visto[complemento], i]
        
        visto[num] = i
    
    return []


# Testando os exemplos do exercício
print("Meus testes - Two Sum")
print("-" * 30)

# Exemplo 1
nums1 = [2, 7, 11, 15]
target1 = 9
resultado1 = two_sum(nums1, target1)
print(f"Teste 1: {nums1} | target {target1}")
print(f"Resposta: {resultado1} (esperado [0,1])")
print()

# Exemplo 2
nums2 = [3, 2, 4]
target2 = 6
resultado2 = two_sum(nums2, target2)
print(f"Teste 2: {nums2} | target {target2}")
print(f"Resposta: {resultado2} (esperado [1,2])")
print()

# Exemplo 3
nums3 = [3, 3]
target3 = 6
resultado3 = two_sum(nums3, target3)
print(f"Teste 3: {nums3} | target {target3}")
print(f"Resposta: {resultado3} (esperado [0,1])")
print()

# Exemplo 4 - array maior
nums4 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
target4 = 10
resultado4 = two_sum(nums4, target4)
print(f"Teste 4: array de 1 a 10 | target {target4}")
print(f"Resposta: {resultado4}")
i, j = resultado4
print(f"Conferindo: {nums4[i]} + {nums4[j]} = {target4}")
print()

# Teste com números negativos
nums5 = [-3, 4, 3, 90]
target5 = 0
resultado5 = two_sum(nums5, target5)
print(f"Teste extra: {nums5} | target {target5}")
print(f"Resposta: {resultado5}")
i, j = resultado5
print(f"Conferindo: {nums5[i]} + {nums5[j]} = {target5}")
print()

print("Fim dos testes!") 
