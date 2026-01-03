
print("1.) 👉 I suggest you , 👉Give only varibles like all natural numbers")
print("2.)  👉You  enter choose and fill the choose like 1,2,3,4,5")
print("3.) 👉Enter choose 1 , you get velocity it mease useing this formal (v = u+at)")
print("4.) 👉Enter choose 2 , you get Displacement it mease useing this formal (s = ut+1/2at^2)")
print("5.) 👉Enter choose 3 , you get velocity but give by question in acceleration and displacement it mease useing this formal (v^2 = u^2+2as)")
print("6.) 👉Enter choose 4 , you get Acceleration it mease useing this formal (a = (v-u)/t)  ,** choose 4 and choose 5 are hybrid of choose 1")
print("7.) 👉Enter choose 5 , you get Time it mease useing this formal (T = (v-u)a)")
print("8.) 👉Enter choose 6 ,Throw the stone upper to downword coming stone are gain velocity [v=(2*g*h)**0.5] ")
print("9.) 👉Enter choose 7 ,Throw the stone upper to downword coming stone are taking Time [T=((2*g*h)** 0.5]\n  ")


choose=int(input("Enter a choose:"))

if(choose==1):   ## v=u+at (u is initial velocity ) and (v is final velocity )
    u=float(input("Enter  👉(initial velocity(u))(m/s):"))
    a=float(input("Enter  👉(Acceleration(a))(m/s^2):"))
    t=float(input("Enter 👉 (Time)(seconed(t)):"))
    v=u+a*t
    print("👉Final velocity (V=u+at) is :>",v,("m/s"),("This is your Answer😎"))

    

elif(choose==2):   ## s=ut+1/2at^2 (S is a Displacement)
        u=float(input("Enter  👉(initial velocity(u))(m/s):>"))
        a=float(input("Enter  👉(Asseleration (a))(m/s^2):>"))
        t=float(input("Enter  👉(Time)(seconed(t)):>"))
        s=u*t+(1/2)*a*t*t
        print("👉Displacement is (S = ut + 1/2 at^2):>",s,("meter"),("👈This is your Answer😎"))



# v^2=u^2 +2as
elif(choose==3): ## V^2 =u^2 +2as( if given by question in Displacement and acceleration and initial velocity find final velocity)
      u=float(input("Enter  👉(initial velocity(u))(m/s):>"))
      a=float(input("Enter  👉(Acceleration(a))(m/s^2):>"))
      s=float(input("Enter  👉(Displacement(s))(meter):>"))
      v = (u*u + 2*a*s)** 0.5
      print("👉velocity (v^2=u^2 +2as):>",v,("m/s"),("This is your Answer😎"))


     
elif(choose==4):   ## a= (v-u)/t (A is initial velocity ) and (v is flocity )
    v=float(input("Enter  👉(Final velocity(v))(m/s):>"))
    u=float(input("Enter  👉(initial velocity(u))(m/s):>"))
    t=float(input("Enter  👉(Time)(seconed(t)):>"))
    a = (v-u)/t
    print("👉Acceleration (A = (v-u))/t) is :>",a,("m/s^2"),("This is your Answer😎"))



elif(choose==5):   ## T =(v - u)/a
    v=float(input("Enter  👉(Final velocity(v))(m/s):>"))
    u=float(input("Enter  👉(initial velocity(u))(m/s)>:"))
    a=float(input("Enter  👉(Acceleration)((A))(m/s^2):>"))
    T = (v-u)/a
    print("👉Time (T = (v-u)/a) is ):>",T,("Second"),("This is your Answer😎"))


elif(choose==6):  ##Throw the stone upper to downword comeing stone are gain velocity [v=(2*g*h)**0.5] 
    g=9.81
    h=float(input("Enter 👉(Hight(H) (or) Displacement(S))(meter):>"))
    V= (2*g*h)**0.5
    print("👉fallig of stone taking  velocity (V = (2*g*h)** 0.5):>",V,("m/s"),("This is your Answer😎"))


    # T = ((2*h)/g)**0.5
elif(choose==7):
     g=9.81
     h=float(input("Enter 👉(Hight(H) (or) Displacement(s))(meter):>"))
     T = ((2*h)/g)**0.5
     print("👉fallig of stone taking  Time (V = (2*g*h)** 0.5):>",T,("Second"),("This is your Answer😎"))

else:
     print(" Sorry Invalid choose ❌ 😔")

     



     
  
    