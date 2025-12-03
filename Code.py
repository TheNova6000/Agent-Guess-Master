import random

def r(a,b):
  a_lis = []
  for i in range(a,b+1):
    a_lis.append(i)
  return a_lis

def even(list_a):
  even_list = []
  for i in list_a:
    if i % 2 == 0:
      even_list.append(i)
  return even_list

def odd(list_a):
  odd_list = []
  for i in list_a:
    if i % 2 != 0:
      odd_list.append(i)
  return odd_list



def prime(list_a):
  prime_list = []
  for i in list_a:
    count = 0
    if i == 1:
      continue
    else:
      for k in range(2,i):
        if i % k == 0:
          count += 1
          break
        else:
          continue
      if count == 0:
        prime_list.append(i)
  return prime_list


def nonprime(list_a):
  nonprime_list = []
  for i in list_a:
    count = 0
    for k in range(2,i):
      if i % k == 0:
        count += 1
        break
      else:
        continue
    if count != 0:
      nonprime_list.append(i)
  return nonprime_list


def squar(list_a):
  squar_list = []
  for i in list_a:
    if i ** 0.5 == int(i ** 0.5):
      squar_list.append(i)
  return squar_list



def notsquar(list_a):
  notsquar_list = []
  for i in list_a:
    if i ** 0.5 != int(i ** 0.5):
      notsquar_list.append(i)
  return notsquar_list



def half(list_a,up_down_event):
  half_list = []
  if up_down_event == "up":
    for i in list_a:
      if i >= (a + int((b-a)/2)):
        half_list.append(i)
  else:
    for i in list_a:
      if i <= (a + int((b-a)/2)):
        half_list.append(i)
  return half_list



def fibonaci(list_a,fibonaci_event):
  fibo = [1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377, 610, 987, 1597, 2584, 4181, 6765,10946, 17711, 28657, 46368, 75025, 121393, 196418, 317811, 514229, 832040,1346269, 2178309, 3524578, 5702887, 9227465, 14930352, 24157817, 39088169, 63245986, 102334155,165580141, 267914296, 433494437, 701408733, 1134903170, 1836311903,2971215073, 4807526976, 7778742049, 12586269025,20365011074, 32951280099, 53316291173, 86267571272, 139583862445, 225851433717, 365435296162, 591286729879, 956722026041, 1548008755920,2504730781961, 4052739537881, 6557470319842, 10610209857723, 17167680177565, 27777890035288, 44945570212853, 72723460248141, 117669030460994, 190392490709135,
    308061521170129, 498454011879264, 806515533049393, 1304969544928657, 2111485077978050, 3416454622906707, 5527939700884757, 8944394323791464, 14472334024676221, 23416728348467685,
    37889062373143906, 61305790721611591, 99194853094755497, 160500643816367088, 259695496911122585, 420196140727489673, 679891637638612258, 1100087778366101931, 1779979416004714189, 2880067194370816120,
    4660046610375530309, 7540113804746346429, 12200160415121876738, 19740274219868223167, 31940434634990099905, 51680708854858323072, 83621143489848422977, 135301852344706746049, 218922995834555169026, 354224848179261915075,
    573147844013817084101, 927372692193078999176, 1500520536206896083277, 2427893228399975082453, 3928413764606871165730, 6356306993006846248183, 10284720757613717413913, 16641027750620563662096, 26925748508234281076009, 43566776258854844738105,
    70492552476708912581414]

  fibonaci_list = []
  if fibonaci_event == "yes":
    for i in list_a:
      if i in fibo:
        fibonaci_list.append(i)
  else:
    for i in list_a:
      if i not in fibo:
        fibonaci_list.append(i)
  return fibonaci_list



#instruction and the ui

print("--------------------------------------------------------------------------------")
print("                                      Welcome                                   ")
print("--------------------------------------------------------------------------------")
print("--------------------------------------------------------------------------------")
print("                       Team 5 Project : Agent Guess Master                      ")
print("--------------------------------------------------------------------------------")
print("--------------------------Instructions to Play the Game-------------------------")
print("--------------------------------------------------------------------------------")
print("                            This is a Guessing Game                             ")
print("--------------------------------------------------------------------------------")
print("The Program will ask you hints of your Game in multiple question")
print("1 Question Range. It's best to give range of 50-70 Numbers ")
print("2 Question Even or Odd. The Answer must be yes or no ")
print("3 Question Prime, Composite or 1 which is Neither. ")
print("      The Answer must be yes or no or neither")
print("4 Question Square or Not Square. The Answer must be yes or no")
print("5 Question Up or Down of half the given range ")
print("which ask if You Number is greater then half of the given range part or less")
print("If its Greater the half Answer is Up and if its less then Half Answer is Down ")
print("6 Question Fibonaci or Not Fibonaci. The Answer must be yes or no")
print("Fibonachi Series = 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 610, 987 ")
print("7 Question Palindrome or Not Palindrome. The Answer must be yes or no")
print("8 Question is for Primes or some Questions which the Program Failed to Succeded")
print("------------------------------------------------------------------------")
print("------------------------------------------------------------------------")



#Code starts from here






a,b = input("Enter the range of numbers in form of (a,b): ").split(",")
a = int(a)
b = int(b)
list_a =r(a,b)
if a < 0 or b < 0 or a > b:
  print("Invalid Input")
  quit()



if len(list_a) == 0:
  print("Invalid Answer Error")
  quit()
elif len(list_a) == 1:
  print("------------------< Agent Guess Master Had Your Number >-------------------")
  print(f"--------------------< Is Your Answer {list_a} >---------------------------")
  quit()








even_event = input("Is Your Number Even or Odd?(Ans like even or odd) ")
even_event = even_event.lower()
if even_event == "even":
  list_a = even(list_a)
elif even_event == "odd":
  list_a = odd(list_a)
  

if len(list_a) == 0:
  print("Invalid Answer Error")
  quit()
elif len(list_a) == 1:
  print("------------------< Agent Guess Master Had Your Number >-------------------")
  print(f"--------------------< Is Your Answer {list_a} >---------------------------")
  quit()






if even_event == "even":
  if a < 2:
    prime_event = input("Is Your Number Prime?(Ans with yes , no , neither) ")
    prime_event = prime_event.lower()
    if prime_event == "yes":
      list_a = prime(list_a)
    elif prime_event == "no":
      list_a = nonprime(list_a)
  else:
    prime_event = "no"
else:
  prime_event = input("Is Your Number Prime?(Ans with yes , no , neither) ")
  prime_event = prime_event.lower()
  if prime_event == "yes":
    list_a = prime(list_a)
  elif prime_event == "no":
    list_a = nonprime(list_a)
  else:
    list_a = [1]





if len(list_a) == 0:
  print("Invalid Answer Error")
  quit()
elif len(list_a) == 1:
  print("------------------< Agent Guess Master Had Your Number >-------------------")
  print(f"--------------------< Is Your Answer {list_a} >---------------------------")
  quit()








if prime_event == "no":
  squar_event = input("Is Your Number Square?(Ans with yes or no) ")
  squar_event = squar_event.lower()
  if squar_event == "yes":
    list_a = squar(list_a)
    
  elif squar_event == "no":
    list_a = notsquar(list_a)


if len(list_a) == 0:
  print("Invalid Answer Error")
  quit()
elif len(list_a) == 1:
  print("------------------< Agent Guess Master Had Your Number >-------------------")
  print(f"--------------------< Is Your Answer {list_a} >---------------------------")
  quit()





up_down_event = input(f"Is Your Number Up or Down of half { a + int((b-a)/2)} number of the range? Ans with up or down ")
up_down_event = up_down_event.lower()
list_a = half(list_a,up_down_event)



if len(list_a) == 0:
  print("Invalid Answer Error")
  quit()
elif len(list_a) == 1:
  print("----------------------< Agent Guess Master Had Your Number >-------------------")
  print(f"-------------------------< Is Your Answer {list_a} >---------------------------")
  quit()





#does the sum of the numbers of digits is 9?
nine_event = input("what is the Sum of the digits of the number? ")

if nine_event == "9":
  list_9 = []
  for i in list_a:
    if i % 9 == 0:
      list_9.append(i)
  list_a = list_9
elif nine_event != "9":
  list_9 = []
  for i in list_a:
    sum = 0
    for k in str(i):
      sum += int(k)
    if sum == int(nine_event):
      list_9.append(i)
  list_a = list_9



if len(list_a) == 0:
  print("Invalid Answer Error")
  quit()
elif len(list_a) == 1:
  print("------------------< Agent Guess Master Had Your Number >-------------------")
  print(f"--------------------< Is Your Answer {list_a} >---------------------------")
  quit()




fibonaci_event = input("Is Your Number comes in Fibonaci Series?(like 1, 1, 2, 3, 5, 8, 13....) ")
fibonaci_event = fibonaci_event.lower()
list_a = fibonaci(list_a,fibonaci_event)



if len(list_a) == 0:
  print("Invalid Answer Error")
  quit()
elif len(list_a) == 1:
  print("------------------< Agent Guess Master Had Your Number >-------------------")
  print(f"-----------------------< Is Your Answer {list_a} >---------------------------")
  quit()




palindrome_event = input("Is Your Number Palindrome?(Ans with yes or no)")
if palindrome_event == "yes":
  palindrome_list = []
  for i in list_a:
    if str(i) == str(i)[::-1]:
      palindrome_list.append(i)
      list_a = palindrome_list
elif palindrome_event == "no":
  pass




if len(list_a) == 0:
  print("Invalid Answer Error")
  quit()
elif len(list_a) == 1:
  print("-----------------------< Agent Guess Master Had Your Number >-------------------")
  print(f"-------------------------< Is Your Answer {list_a} >---------------------------")
  quit()
elif len(list_a) > 1:
  b = random.choice(list_a)
  print("------------------< Agent Guess Master Had Your Number >-------------------")
  print(f"--------------------< Is Your Answer {b} 1 out of {len(list_a)} >---------------------------")


last_event = input("Did Agent Guess Master Succeed to Guess Your Number?(Ans with yes or no) ")
if last_event == "yes":
  print("----------------------< Thank You for Playing the Game >-----------------------")
  quit()
elif last_event == "no":
  print("---------------< Sorry for Inconvenience , Let's try to Narrow Down More >---------------")
  list_a.remove(b)

if len(list_a) == 0:
  print("Invalid Answer Error")
  quit()
elif len(list_a) == 1:
  print("------------------< Agent Guess Master Had Your Number >-------------------")
  print(f"-----------------------< Is Your Answer {list_a} >---------------------------")
  quit()






divisiblity_event = int(input("Is Your Number Divisible by which number? "))
if divisiblity_event == 0:
  print("Invalid Input")
  divisiblity_event = int(input("Is Your Number Divisible by which number? "))
elif divisiblity_event == 1:
  print("Invalid Input")
  divisiblity_event = int(input("Is Your Number Divisible by which number? "))
if even_event == "even":
    if divisiblity_event == 2:
      print("invalied input give me other Number Divisible other then 2")
      divisiblity_event = int(input("Is Your Number Divisible by which number? "))

divisiblity_list = []
for i in list_a:
  if i % divisiblity_event == 0:
    divisiblity_list.append(i)
list_a = divisiblity_list

print(list_a)
