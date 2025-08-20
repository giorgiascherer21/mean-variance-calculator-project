import numpy as np

def calculate(list):
   if len(list) !=9:
       raise ValueError ("List must contain nine numbers.")


   matrix = np.array(list).reshape(3, 3)


   mean_cols = matrix.mean(axis=0).tolist()
   mean_rows = matrix.mean(axis=1).tolist()
   mean_all = matrix.mean().item()


   var_cols = matrix.var(axis=0).tolist()
   var_rows = matrix.var(axis=1).tolist()
   var_all = matrix.var().item()


   std_cols = matrix.std(axis=0).tolist()
   std_rows = matrix.std(axis=1).tolist()
   std_all = matrix.std().item()


   max_cols = matrix.max(axis=0).tolist()
   max_rows = matrix.max(axis=1).tolist()
   max_all = matrix.max().item()


   min_cols = matrix.min(axis=0).tolist()
   min_rows = matrix.min(axis=1).tolist()
   min_all = matrix.min().item()


   sum_cols = matrix.sum(axis=0).tolist()
   sum_rows = matrix.sum(axis=1).tolist()
   sum_all = matrix.sum().item()


   calculations = {
       'mean':[mean_cols, mean_rows, mean_all],
       'variance': [var_cols, var_rows, var_all],
       'standard deviation': [std_cols, std_rows, std_all],
       'max': [max_cols, max_rows, max_all],
       'min': [min_cols, min_rows, min_all],
       'sum': [sum_cols, sum_rows, sum_all],
   }      
   return calculations



