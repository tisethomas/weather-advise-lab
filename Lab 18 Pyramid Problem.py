"""
Tise Thomas
Lab 18 Pyramid Problem
3-18-24
COP1000-4
"""
blocks = int(input("Enter the number of blocks: "))
height = 0              # initialized counter
blocks_used = 0   # initialized accumlator

while blocks_used < blocks:
    height += 1
    blocks_used += height
    print ('height:' , height, 'blocks used:' , blocks_used)
#
# Write your code here.
#    
elif blocks_used > blocks:

    blocks_used -= height
    print("height:" , height, 'blocks used:' , blocks_used)
print("The height of the pyramid:", height)
print( "left over blocks" , blocks - blocks_used)
