# import scipy
import streamlit as st
import pandas as pd

# from txt_to_list import convert_to_table

def convert_to_table(filename:str):
    table = []
    with open(filename) as file:
        lines = file.readlines()
        # for line in lines
        for line in lines:
            linelist = line.split()
            table.append(float(linelist[-4]+linelist[-3]+linelist[-2]))
    
    return table
    


class Lifetable:
    
    def __init__(self,table,start_year):
        self.start = start_year
        self.table = table
        self.max = start_year+len(self.table)-1

    def survive(self,initial,period):
        if initial+period>self.max:
            raise ValueError("Age is too large")
        res = self.table[initial+period-self.start]/self.table[initial-self.start]
        return res

    def death(self,initial,period):
        if initial+period>self.max:
            raise ValueError("Age is too large")
        return 1-self.survive(initial,period)

    
    def deferred_death(self,initial,defer,period):
        survival_prob = self.survive(initial,defer)
        death = 1- self.survive(initial+defer,period)
        return survival_prob *death
    
    def disc_assurance_EV(self,interest,start,end=None,select = False):
        if select == True:
            raise ValueError("Not implemented yet.")
        if end == None:
            end = len(self.table) + self.start -1
            # raise ValueError("Not implmented yet")
        if end>=len(self.table) + self.start :
            raise ValueError("Age is Too large (Assurance_EV)")
        # start_index = 
        res = 0
        # temp_count = 0
        for i in range(start,end):
            prob = self.deferred_death(start,i-start,1)
            value = 1/((1+interest)**(i-start+1))
            res += prob * value
        # print(f'Added {temp_count} times')
        
        
      
        return res

    def disc_assurance_var(self,interest,start,end=None,select=False):
        if select == True:
            raise ValueError("Not Implemented Yet")
        if end == None:
            end = len(self.table)+self.start-1
        
        if end>=len(self.table) + self.start :
            raise ValueError("Age is Too large (Assurance_EV)")
        
        res = self.disc_assurance_EV((1+interest)**2-1,start,end,select) - self.disc_assurance_EV(interest,start,end,select)
        return res
    
    def disc_annuity_EV(self,interest,start,end=None,select=False,):

        #Error checking
        if select == True:
            raise ValueError("Not Implemented Yet")
        if end == None:
            end = len(self.table)+self.start-1
        
        if end>=len(self.table) + self.start :
            raise ValueError("Age is Too large (Assurance_EV)")
        
        # value
        res = 0
        value = 0
        for i in range(start,end):
            prob = self.deferred_death(start,i-start,1)
            value += 1/((1+interest)**(i-start))
            res += prob * value
        
        return res
    

    def reserve_discrete(self,interest,start,reserve_year,end=None,premium="Fair"):
        if end != None:
            if start+reserve_year > end:
                raise ValueError("Cannot resrve beyond the end year!")
        #Fair premium calculation
        if premium == "Fair":
            premium = self.disc_assurance_EV(interest,start,end)/self.disc_annuity_EV(interest,start,end)
        
        A_x_k = self.disc_assurance_EV(interest,start+reserve_year,end)
        a_x_k = self.disc_annuity_EV(interest,start+reserve_year,end)

        print(f'The type of premium is {type(premium)} and the value is {premium}')
        res = A_x_k - a_x_k * premium
        return res

    def reserve_prev(self,interest,start,current_year,current_reserve,end=None,premium="Fair"):
        """
        Docstring for reserve_successive
        
        :param self: Description
        :param interest: Description
        :param start: Description
        :param current_year: Description
        :param current_reserve: Description
        :param end: Description
        :param premium: Description
        """
        if type(current_year)!=int or current_year < 1:
            raise ValueError("Wrong type or too small")
        if premium == "Fair":
            premium = self.disc_assurance_EV(interest,start,end)/self.disc_annuity_EV(interest,start,end)
        
        q_x_t = self.death(start+current_year,1)
        p_x_t = self.survive(start+current_year,1)
        res = q_x_t - premium + p_x_t*current_reserve/(1+interest)

        return res

        


            


    
    def disc_annuity_var(self,interest,start,end=None,select=False):
         #Error checking
        if select == True:
            raise ValueError("Not Implemented Yet")
        if end == None:
            end = len(self.table)+self.start-1
        
        if end>=len(self.table) + self.start :
            raise ValueError("Age is Too large (Assurance_EV)")
        
        pass
    
    def both_survive(self,x,y,period):
        """
        Docstring for both_survive
        
        :param self: Description
        :param start_x: Description
        :param end_x: Description
        :param period: Description
        """
        if x+period > self.max or y+period > self.max:
            raise ValueError("not implemented yet")
        return self.survive(x,period)*(self.survive(y,period))


    def oneperson_survives(self,x,y,period):
        """
        Docstring for oneperson_survives
        
        :param self: Description
        :param start_x: Description
        :param end_x: Description
        :param period: Description
        """
        if x+period > self.max or y+period > self.max:
            raise ValueError("not implemented yet")
        return 1-self.death(x,period)*(self.death(y,period))
        pass

    def joint_contract_EPV(self,interest,x_start,y_start,period = None):
        """
        Docstring for joint_contract_EPV 
        Returns the expected value of a discrete joint contract
        
        :param self: The data table this corresponds to.
        :param interest: Description
        :param x_start: Description
        :param y_start: Description
        :param period: Description
        """
        res = 0
        max_age = max(x_start,y_start)
        if period ==None:
            period = self.max - max_age
        for i in range(self.max - max_age):
            p_t_x = self.survive(x_start,i)
            p_t_y = self.survive(y_start,i)
            if p_t_x * p_t_y > 0:
                q_xt = self.death(x_start+i,1)
                q_yt = self.death(y_start+i,1)
                res += p_t_x*p_t_y*(q_xt+q_yt)/((1+interest)*(i+1))
        return res

        pass


        
    #     #Whole life assurance
    #     if end is None:
        
        
    #     else:


    
# def compute_discrete_annuity_EV(lifetable,interest_rate):

#     scipy.

if __name__ == "__main__":
    table = convert_to_table("lifetable.txt")
    print(table)
    lifetable = Lifetable(table,17)
    print(len(lifetable.table))
    print(lifetable.max)
    res2 = lifetable.survive(72,45)
    print(res2)


    res3 = lifetable.disc_assurance_EV(0.04,50,52)

    # res4 = lifetable.assurance_EV(0.04,50,117)
    res4 = lifetable.disc_assurance_EV(0.04,17,)
    res5 = lifetable.disc_assurance_EV(0,17,117)

    res6 = lifetable.joint_contract_EPV(0.04,17,17)
    print(res3)
    print(res4)
    print(res6)
