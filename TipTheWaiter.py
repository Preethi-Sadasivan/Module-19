def tip_the_waiter(bill_amount, tip_percentage) :
    """
    Calculate the total amount to be paid including tip.
    """
    tip_amount = bill_amount * (tip_percentage / 100)
   
    return (tip_amount)

Bill_Amount = 1000

print ("Waiter's tip is",tip_the_waiter(Bill_Amount,10))
print ("The total amount to be paid is",Bill_Amount + tip_the_waiter(Bill_Amount,10))