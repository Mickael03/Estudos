unprinted_designs = ['iphone case', 'robot pendant', 'dodecahedron']
completed_models = []

def print_models(unprinted_designs, completed_models):
    while unprinted_designs:
        current_design = unprinted_designs.pop()
        print("Printing model: " + current_design)
        completed_models.append(current_design)


def show_completed_models(completed_models):
    print("\nThe following models have been printed:")
    for completed_model in completed_models:
        print(completed_model)

import printing_functions
printing_functions.print_models(unprinted_designs, completed_models)
printing_functions.show_completed_models(completed_models)

import printing_functions as nm
nm.print_models(unprinted_designs, completed_models)
nm.show_completed_models(completed_models)

from printing_functions import *
print_models(unprinted_designs, completed_models)
show_completed_models(completed_models) 

from printing_functions import print_models
print_models(unprinted_designs, completed_models)
show_completed_models(completed_models) 

from printing_functions import print_models as nf
print_models(unprinted_designs, completed_models)
show_completed_models(completed_models)