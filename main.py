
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
    


