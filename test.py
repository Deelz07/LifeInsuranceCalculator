import unittest
# import lifei
import lifeinsurancetable as LI 
import continuousassurance as CA
import nontablecalcs as NT
import msm
import numpy as np
# from LifeInsuranceCalculator.txt_to_list import convert_to_table


class testLifetable(unittest.TestCase):
    table = LI.convert_to_table('lifetable.txt')
    
    lifetable = LI.Lifetable(table,17)
    def test_survival(self):

        res1 = testLifetable.lifetable.survive(17,1)
        self.assertEqual(res1,0.9994)

        res2 = testLifetable.lifetable.survive(72,18)
        self.assertAlmostEqual(res2,0.21715591064)
    
    def test_deferred_death(self):
        res1 = testLifetable.lifetable.deferred_death(17,0,1)
        self.assertAlmostEqual(res1,0.0006)

        res2 = testLifetable.lifetable.deferred_death(23,7,2)
        self.assertAlmostEqual(res2,0.0011868923)
    
    def test_assurance_EV(self):

        #Testing whole life assurance
        res1 = testLifetable.lifetable.disc_assurance_EV(0.04,50)
        self.assertAlmostEqual(res1/10,0.32907/10)

        res2 = testLifetable.lifetable.disc_assurance_EV(0.06,73)
        self.assertAlmostEqual(res2/100,0.53236/100)

        res3 = testLifetable.lifetable.disc_assurance_EV(0.04,60)
        self.assertAlmostEqual(res3/10,0.45640/10)
        #Test for the case where it is alsm

        #Testing partial assurance
        res4 = testLifetable.lifetable.disc_assurance_EV(0.04,50,60)
        test_4 = res1 - ((1.04)**(-10))*testLifetable.lifetable.survive(50,10)*res3
        self.assertAlmostEqual(res4/100,test_4/100)
    
    def test_annuity_EV(self):

        res1 = testLifetable.lifetable.disc_annuity_EV(0.04,50,117)

        self.assertAlmostEqual(res1/10000,17.444/10000)

        res2 = testLifetable.lifetable.disc_annuity_EV(0.04,50,100)

    def test_relationship_annuity_assurance(self):
        interest = 0.04
        ann1 = testLifetable.lifetable.disc_annuity_EV(interest,50,117)
        ass1 = testLifetable.lifetable.disc_assurance_EV(interest,50,117)
        p_x_n = testLifetable.lifetable.survive(50,67)
        
        self.assertAlmostEqual(ann1,(1-p_x_n-ass1)/(1-(1+interest)**(-1)))

        interest = 0.04
        ann1 = testLifetable.lifetable.disc_annuity_EV(interest,50,60)
        ass1 = testLifetable.lifetable.disc_assurance_EV(interest,50,60)
        p_x_n = testLifetable.lifetable.survive(50,10)
        
        self.assertAlmostEqual(ann1,(1-p_x_n-ass1)/(1-(1+interest)**(-1)))

    def test_jointassurance_EPV(self):
        i = 0.04
        # res1 = testLifetable.lifetable.joint_contract_EPV
    
    def test_reserve(self):
        res1 = testLifetable.lifetable.reserve_discrete(0.04,60,7)
        self.assertAlmostEqual(res1/1000,0.18527/1000)

        res2 = testLifetable.lifetable.reserve_discrete(0.04,60,0)
        self.assertAlmostEqual(res2,0)

        res3 = testLifetable.lifetable.reserve_discrete(0.04,60,57)
        self.assertAlmostEqual(res3,0)

        res4 = testLifetable.lifetable.reserve_discrete(0.04,50,1)
        self.assertAlmostEqual(res4/100,0.01715044542/100)

    # def test_reserve_prev(self):
    #     # current_res_1 = testLifetable.lifetable.reserve_discrete(0.04,50,1)
    #     # prev_res_1 = testLifetable.lifetable.reserve_discrete(0.04,50,0)
    #     # res1 = testLifetable.lifetable.reserve_prev(0.04,50,1,current_res_1)
    #     # self.assertAlmostEqual(res1/1000,prev_res_1/1000)

    #     current_res_2 = testLifetable.lifetable.reserve_discrete(0.04,60,7)
    #     prev_res_2 = testLifetable.lifetable.reserve_discrete(0.04,60,6)
    #     res2 = testLifetable.lifetable.reserve_prev(0.04,60,7,current_res_2)
    #     self.assertAlmostEqual(res2/1000,prev_res_2/1000)

    def test_reserves_nonunit(self):
        res1 = NT.reserves_unit_linked([-2,11,-5,6,-8,9])
        self.assertEqual(res1,([-2,4,0,0,0,9],[0,0,7,2,8,0]))

        res1 = NT.reserves_unit_linked([-2,11,-5,6,-8,9])
        self.assertEqual(res1,([-2,4,0,0,0,9],[0,0,7,2,8,0]))





class testOtherContracts(unittest.TestCase):
    def test_UL_contracts(self):
        res1 = NT.final_value_UL(100,2,50,1,0.8,0.9,[0.08,0.1])
        self.assertAlmostEqual(res1,125.136)


        res2 = NT.final_value_UL(100,2,50,1,0.8,0.9,[0.08,0.1],0.01,10)
        # self.assertEqual(res2,??.396) #need to fix
                         

        #Tutorial Q
        res3 = NT.final_value_UL(19000,4,0,1,1,1,[0.029,0.031,0.032,0.034],0,100)
        self.assertAlmostEqual(res3/100,21189.2536753/100)

        res4 = NT.final_value_UL(19000,4,20000,1,1,1,[0.029,0.031,0.032,0.034],0,100)
        self.assertAlmostEqual(res4/100,85214.3682373/100)

        res5 = NT.final_value_UL(1,25,1,1,1,1,[0.035]*25)
        self.assertAlmostEqual(res5,40.3131016776)



class MSM(unittest.TestCase):
    def test_survive_fixed_transitions(self):
        res1 = msm.dependant_probability_matrix(0,2,np.array([[0.9,0.08,0.02],[0.7,0.25,0.05],[0,0,1]]),2)
        self.assertEqual(res1,0.042)

    def test_force(self):
        res1 = msm.force_of_decrement(0.2)
        self.assertAlmostEqual(res1,0.22314355)
    
    def test_independant_probabilities(self):
        res1 = msm.independant_probability([0.1,0.2])
        test1 = [0.112095999,0.211626]
        self.assertEqual(len(res1),len(test1))
        for i in range(len(res1)):
            self.assertAlmostEqual(res1[i]/100,test1[i]/100)
    
    def test_independant_continuous(self):
        res1 = msm.dependant_prob_continuous([0.112095999,0.211626])
        test1 = [0.1,0.2]
        self.assertEqual(len(res1)/100,len(test1)/100)
        for i in range(len(res1)):
            self.assertAlmostEqual(res1[i]/100,test1[i]/100)
        
        res2 = msm.dependant_prob_continuous([0.004,0.11])
        test2 = [0.00377587498883,0.1097841250]
        self.assertEqual(len(res2)/100,len(test2)/100)
        for i in range(len(res2)):
            self.assertAlmostEqual(res2[i]/100,test2[i]/100)

    def test_independant_all(self):
        res1 = msm.dependant_prob_from_independant([0.004,0.11],[True,False])
        test1 = [0.004,0.10956]
        self.assertEqual(len(res1)/100,len(test1)/100)
        for i in range(len(res1)):
            self.assertAlmostEqual(res1[i]/100,test1[i]/100)
        
        res2 = msm.dependant_prob_from_independant([0.112095999,0.211626,0.1],[True,True,False])
        test2 = [0.1,0.2,0.07]
        self.assertEqual(len(res2)/100,len(test2)/100)
        for i in range(len(res2)):
            self.assertAlmostEqual(res2[i]/100,test2[i]/100)
        


    



        # self.assertEqual(res1,[])
    
    


class profitTesting(unittest.TestCase):

    def test_profit_vector(self):
        res1 = NT.annual_profit_vector(8000,1500,0.08,0,[9300,12075,25075],[0.93,0.05,0.02],35,0)
        self.assertAlmostEqual(res1,467.95)


# class testContinuousAssurance(unittest.TestCase):
    
#     def testL_xgeneration(self):
#         res1 = CA.generate_cubic_lifefunction(1,0,1)
#         return
#         # self.assertEqual
    
    # def test








if __name__ == "__main__":
    unittest.main()