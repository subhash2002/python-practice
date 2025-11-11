num=3


def pattern1():
    spaces=0
    stars=3
    for row in range(num):
        for sp in range(spaces):
            print(' ',end=' ')
        for column in range(stars):
            if row==0 or column==0 or row+column==num-1:
                print('*',end=' ')
            else:
                print(' ',end=' ')
        spaces+=1
        stars-=1
            
        print()

def pattern2(num):
    column=1
    for row in range(num):
        for col in range(column):
            if col == 0 or row==num-1 or col==row:
                print('*',end=' ')

            else:
                print(' ',end=' ')
        print()
        column+=1

def pattern3(num):
    spaces=num-1
    stars=1
    for lines in range(num):
        for sp in range(spaces):
            print(' ',end=' ')
        for st in range(stars):
            if st==0 or lines==num-1 or lines==st-lines:
                print('*',end=' ')
            else:
                print(' ',end=' ')
        print()
        stars+=2
        spaces-=1

def pattern4(num):
    stars=num*2-1
    spaces=0
    for lines in range(num):
        for sp in range(spaces):
            print(' ',end=' ')
        for st in range(stars):
            if lines==0 or st==0 or st==stars-1:
                print('*',end=' ')
            else:
                print(' ',end=' ')
        print()
        stars-=2
        spaces+=1
pattern4(3)






    
                    
        


            
