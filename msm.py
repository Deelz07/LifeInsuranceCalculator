import numpy as np
import sympy as sp
def dependant_probability_matrix(start,end,transition_matrix:np.array,duration:int):
    """
    Docstring for probaility_occurence
    
    :param start: Description
    :param end: Description
    :param transition_matrix: Description
    :type transition_matrix: list
    """

    power_array = np.linalg.matrix_power(transition_matrix, duration)

    return power_array[start,end]

    #Perhaps adjacency matrix to 

    #Method compute (duration)th power of the transition_matrix and multiply

    #Why?

def independant_probability(dependant_prob:list) -> list:
    """
    Docstring for independant_probability

    Returns a list of probabilities corresponding to the indepedant probaility for each decrement
    
    :param dependant_prob: Description
    :type dependant_prob: list
    :return: Description
    :rtype: list
    """
    n = len(dependant_prob)
    total_decrement_prob = sum(dependant_prob)
    force_of_total_decrement = force_of_decrement(total_decrement_prob)

    res = []
    for i in range(n):
        current_force = force_of_total_decrement * dependant_prob[i]/total_decrement_prob
        prob_independant = 1-np.exp(-current_force)
        res.append(prob_independant)

    return res
    # pass

def dependant_prob_continuous(independant_prob:list):
    """
    Docstring for dependant_prob_continuous
    
    :param independant_prob: Description
    :type independant_prob: list
    """
    #Compute force
    n = len(independant_prob)
    forces = []
    total_force = 0
    for i in range(n):
        force = -np.log(1-independant_prob[i])
        total_force += force
        forces.append(force)
    
    total_death_prob = 1- np.exp(-total_force)

    res = []
    for i in range(n):
        res.append(total_death_prob * forces[i]/total_force)
    
    return res


def dependant_prob_from_independant(independant_prob:list,continuous:list):
    """
    Docstring for dependat_prob_continuous_inputs

    A function that returns dependant probabilities for both continuously applied decrements as well as decrements applied 
    at the end of each period.
    :param indepedant_prob: Description
    :type indepedant_prob: list
    """
    n = len(independant_prob)
    continuous_prob = []
    indices = []
    for i in range(n):
        if continuous[i]:
            continuous_prob.append(independant_prob[i])
            indices.append(i)
    cont_res = dependant_prob_continuous(continuous_prob)
    total_cont_prob = float(sum(cont_res))

    # if type

    #Output values
    index = 0
    res = []
    for i in range(n):
        if continuous[i]: #Use 
            res.append(cont_res[indices[i]])
            index += 1
        else:

            res.append((1-total_cont_prob)*independant_prob[i])

        
    return res


def force_of_decrement(prob):
    return -np.log(1-prob)

def force_of_growth(unit_growth:float):
    """
    Docstring for force_of_growth
    Returns force of growth corresponding to each length
    :param unit_prob: Description
    :type unit_prob: float
    """
    pass