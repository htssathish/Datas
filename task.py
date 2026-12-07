class Square:
	def Area(self):
		self.a=int(input("whats a?"))
		self.A=self.a*self.a
		return self.A
class Circle:
	def Area(self):
		self.p=float(input("whats p?"))
		self.r=int(input("whats r?"))
		self.A=self.p*self.r
		return self.A
class Triangle:
	def Area(self):
		self.hl=float(input("whats hl?"))
		self.b=int(input("whats g?"))
		self.h=int(input("whats h?"))
		self.T=self.hl*self.b*self.h 
		return self.T 

class Rectangle:
	def Area(self):
		self.l=float(input("Whats l?"))
		self.w=float(input("Whats w?"))
		self.R=self.l*self.w
		return self.R
def shapes(A):
		return A.Area()
S=Square()
C=Circle()
T=Triangle()
R=Rectangle()
print(shapes(S))
print(shapes(C))
print(shapes(T))
print(shapes(R))
