'''

Welcome to GDB Online.
GDB online is an online compiler and debugger tool for C, C++, Python, Java, PHP, Ruby, Perl,
C#, OCaml, VB, Swift, Pascal, Fortran, Haskell, Objective-C, Assembly, HTML, CSS, JS, SQLite, Prolog.
Code, Compile, Run and Debug online from anywhere in world.

'''
while True:
    print(" MENU\n", "penjumlahan[+]\n","pengurangan[-]\n","perkalian[*]\n", "pembagian[/]\n")
    input1 = input("pilih operasi[+,-,*,/]")

    if input1 == "+" :
       input2 = int(input("anka 1 : "))
       input3 = int(input("anka 2 : "))
       print("hasil : ", input2 + input3)

    
    elif input1 == "-":
        input2 = int(input("anka 1 : "))
        input3 = int(input("anka 2 : "))
        print("hasil : ", input2 - input3)


    elif input1 == "*":
        input2 = int(input("anka 1 : "))
        input3 = int(input("anka 2 : "))
        print("hasil : ", input2 * input3)

    elif input1 == "/":
        input2 = int(input("anka 1 : "))
        input3 = int(input("anka 2 : "))
        print("hasil : ", input2 / input3)
     
     
    else :
        print("Error: Operasi tidak valid!")
    


