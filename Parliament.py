sena_list = []
while True:
    sen = int (input ("Sen ra vared konid: "))
    if sen == -1:
        break
    elif sen in sena_list:
        print ("Repeated Age!")
    elif 10 <= sen <= 90:
        sena_list.append(sen)
    else:
        print ("Invalid Age!")
max_sena = max (sena_list)
sena_list.remove (max_sena)
second_max_sena = max (sena_list)

print (f"Maximum Age:{max_sena}")
print (f"Secondmax Age: {second_max_sena}")