def final_value_UL(initial_allocation:float,duration:int,prem:float, frequency:int,allocation_ratio:float, 
                   bid_offer_spread:float,returns:list,fund_mgmt_fee_ratio:int=0,policy_fee:int=0):
    if allocation_ratio > 1:
        raise ValueError(f'allocation_ratio cannot be more than 1. It is currently {allocation_ratio}')
    
    if bid_offer_spread > 1:
        raise ValueError(f'Bid-offer spread cannot be more than 1. It is currently {bid_offer_spread}')
    
    if type(frequency)!=int or type(duration)!=int:
        raise ValueError('Durations need to be integers')
    
    true_allocation = allocation_ratio * bid_offer_spread
    
    value = initial_allocation * true_allocation
    for i in range(len(returns)-1):
        value = value * (1+ returns[i])*(1-fund_mgmt_fee_ratio) - policy_fee + prem * true_allocation
    
    value = value * (1+returns[-1])
    

    #correct for overadding premiums
    # value = value - prem * true_allocation

    rev_returns = list(reversed(returns))
    cum_returns_rev = []
    accumulation = 1

    for i in range(len(rev_returns)):
        accumulation *= (1+rev_returns[i])
        cum_returns_rev.append(accumulation)
    
    
    cum_returns = list(reversed(cum_returns_rev))

    value_alternate = 0
    for i in range(len(rev_returns)):
        if i==0:
            value_alternate += cum_returns[i]*initial_allocation * true_allocation
        else:
            value_alternate += cum_returns[i]*prem * true_allocation

    if fund_mgmt_fee_ratio == 0 and policy_fee == 0:
        if 0.00001 <= value_alternate - value <= 0.00001:
            print(f'Value method 1 is {value} and from method 2 is {value_alternate}')
            raise ValueError("Not passing equaltiy test")
    else:
        print("This test not implemented yet")
        pass
        #Pass - Nothing happened yet

    #Final_checks - Compute the other way with cumulative returns to verify answer is correct!
    return value
    

    # if duration * frequency != len(returns)
    # cumulative_returns = []
    # initial_return = 1
    # for i in range()

    final_value = 0


def annual_profit_vector(reserve_st,prem,int_rate,bank_start,risk_values:list,risk_prob:list,initial_exp,end_exp):
    """
    Returns annual expected profit for contracts that are active at the start of the period
    
    :param reserve_st: Description
    :param reserve_end: Description
    :param prem: Description
    :param int_rate: Description
    :param bank_start: Description
    :param risk_values: Description
    :type risk_values: list
    :param risk_prob: Description
    :type risk_prob: list
    :param other_exp: Description
    """
    if len(risk_values)!= len(risk_prob):
        raise ValueError("The lists should be equal length.")
    
    if sum(risk_prob)!= 1:
        raise ValueError("The probabilities do not sum to 1")
    
    reserve_exp =  - reserve_st #Usually an expense but maybe profitable.
    interest_rev = int_rate * bank_start

    exp_prob = 0
    for i in range(len(risk_values)):
        exp_prob += risk_values[i]*risk_prob[i]

    inflows = (reserve_st + prem - initial_exp)*(1+int_rate)
    return inflows - exp_prob - end_exp

def negative(values:list):
    for i in range(len(values)):
        if values[i]<0:
            return True
    return False

def reserves_unit_linked_interest(annual_netcashflows:list,interest)->(list,list):
    """
    Docstring for reserves_unit_linked

    Returns the reserves and the updated expected cashflows if we set up a reserve
    
    :param annual_netcashflows: Description
    :type annual_netcashflows: list
    """
    
    if len(annual_netcashflows)<2:
        raise ValueError("Too small to do anything")
    
    new_cashflows = annual_netcashflows[:]
    n = len(annual_netcashflows)
    reserves = [0]*n
    for i in range(n-1,0,-1):
        if new_cashflows[i] < 0:
            neg_amount = new_cashflows[i]
            new_cashflows[i]=0
            new_cashflows[i-1]+= neg_amount
            reserves[i]-= neg_amount
    
    return new_cashflows,reserves
    


            

    
    

        

    
    


def annual_profit_signature(annual_profit_vector:list,annual_surivival_prob:list):
    """
    Docstring for annual_profit_signature

    Note: 
    
    :param reserves_st: Description
    :param reserve_end: Description
    :param interest: Description
    :param death_prob: Description
    :param risk_values: Description
    :type risk_values: list
    :param risk_prob: Description
    :type risk_prob: list
    :param renewal: Description
    """
    pass



