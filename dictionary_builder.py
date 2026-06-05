import time
dict_keys=[]
dict_values=[]
print('fill up key list')

while True:
    key_item = input("enter a key: ").strip()
    dict_keys.append(key_item)
    status=input("are you through? ((yes/no):").strip().lower()
    if status=="yes":
        break
    
print()
print("fill value list")
while True:
    value_item= input("enter a value:").strip()
    dict_values.append(value_item)
    status=input("are you through?(yes/no):").strip().lower()
    if status=="yes": break
        
if len(dict_keys) !=len(dict_values):
    print("\nerror: the number of keys dont match the number of values")
else:
    print("lengths match. proceed",end="", flush=True)
    
    for _ in range(3):
        time.sleep(1)
        print(".", end="", flush=True)
        
    print()
    generated_dict={}    
    for index in range(len(dict_keys)):
        generated_dict[dict_keys[index]]=dict_values[index]
        
    # result
    print("\ngenerated dict:")
    print(generated_dict)
        