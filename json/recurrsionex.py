def dummy(num):
    
    if num==0:
        return
    print(num)
    num-=1
    val=dummy(num)
    print ('hii',num)
val=dummy(6)
print(val)
