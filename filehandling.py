#open(filename,mode)
#mode-w-write,r-read,a-append,x-create
#read

#write
y=open('demo.txt','w')
y.write("hello world")
y.close()
#append
z=open('example.txt','a')
z.write('\n this is appended text')
z.close()