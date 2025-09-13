demo_list =[1, 'hello' , 1.34, [1,2,3,4]]
colors = ['red' , 'green' , 'blue']

numbers_list = list((1,2,3,4))
print(numbers_list)
print(type(numbers_list))

# r = list(range(1,101))
# print(r)
# type(dir(colors))
# print(dir(colors))
# print (len(colors))
# print(len(demo_list))
# print(colors[1]) # contenido del caracter 1
# print('green' in colors)

# print(colors)
# colors[1] = 'yellow'
# print(colors)
# colors.append('violet') #solo admite un valor
# colors.extend(['violet , brown']) # la lista de elementos los toma como uno solo
# colors.extend(['pink , blue']) # la lista de elementos los toma como uno solo con tupla() marca error

# colors.insert(0, 'Violet')
# colors.insert(len(colors), 'Black')

# colors.pop() # elimina el ultimo elemento si no le doy el indice
# colors.pop(2)
# colors.remove('red')
# #colors.clear()

colors.sort() #Ordena alfabeticamente
colors.sort(reverse=True) # orden inverso
print(colors)

print(colors.index('blue'))
print(colors.count('red'))