# Demo Question:
# The true value of pi is 3.14159265. If an approximate value 3.1416 is used,
# calculate the absolute error, relative error, and percentage error.

def error_analysis(true_value, approx_value):
    absolute_error = abs(true_value - approx_value)
    relative_error = absolute_error / abs(true_value)
    percentage_error = relative_error * 100

    return absolute_error, relative_error, percentage_error

true_value = 3.14159265
approx_value = 3.1416

abs_err, rel_err, pct_err = error_analysis(true_value, approx_value)

print(f"True value       : {true_value}")
print(f"Approximate value: {approx_value}")
print(f"Absolute error   : {abs_err:.8f}")
print(f"Relative error   : {rel_err:.8f}")
print(f"Percentage error : {pct_err:.6f} %")