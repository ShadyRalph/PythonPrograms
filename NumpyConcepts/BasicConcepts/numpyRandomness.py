from numpy import *
#rand()
print("rand(d0,d1,...dn dimensions): generates random intervals from [0,1)\n")
arr=random.rand(4)
print(arr,"\n")
arr=random.rand(4,3)
print("4x3:",arr,"\n")
arr=random.rand(2,4,3)
print("2x4x3:\n",arr,"\n")

#randn()
print("randn(d0,d1,...dn dimensions): generates random intervals between(−∞, ∞)\n")
#Generates samples from a standard normal distribution (mean μ = 0, std σ = 1)
# Most values lie within 3 standard deviations of the mean (≈ −3 to 3)
# ~68% of values are between −1 and 1
# ~95% are between −2 and 2
# ~99.7% are between −3 and 3
# This is called the 68-95-99.7 rule of the normal distribution.
arr=random.randn(4)
print(arr,"\n")
arr=random.randn(4,3)
print("4x3:",arr,"\n")
arr=random.randn(2,4,3)
print("2x4x3:\n",arr,"\n")

#normal()
print("normal(loc=mean,scale=stdev,size=dimensions):\n")
arr=random.normal(3,2,size=4)
print(arr,"\n")
arr=random.normal(3,2,size=(4,3))
print("4x3:",arr,"\n")
arr=random.normal(3,2,size=(2,4,3))
print("2x4x3:\n",arr,"\n")

#randint()
print("randint(min,max,dimensions): generates random intervals from [0,1)\n")
arr=random.randint(1,10,4)
print(arr,"\n")
arr=random.randint(1,20,(4,5))
print("4x3:",arr,"\n")
arr=random.randint(1,20,(2,4,3))
print("2x4x3:\n",arr,"\n")

#seed(starting state)
print("seed(starting state):")
random.seed(100)
arr=random.randint(1,10,4)
print(arr,"\n")#[9 9 4 8]
random.seed(100)#reseting the state
arr=random.randint(1,10,4)
print(arr,"\n")#[9 9 4 8]#same seqn will be generated
#not resseting the state
arr=random.randint(1,10,4)
print(arr,"\n")#it will print next 4 in the seqn if the state is not reset
