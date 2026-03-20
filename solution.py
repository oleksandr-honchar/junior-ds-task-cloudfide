# 1. Validate new_column name
# 2. Identify operator (+, -, *) and split role
# 3. Perform the operation and add new column to df

import pandas as pd
import re

def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:
    # Validate new_column name
    if not re.match(r'^[A-Za-z_]+$', new_column):
        return pd.DataFrame([])

    # Identify operator(s) and operands
    operators = ['+', '-', '*']
    total_operators = sum(role.count(op) for op in operators)
    if total_operators != 1:
        return pd.DataFrame([])
        
    used_operator = None
    for op in operators:
        if op in role:
            used_operator = op
            break
        
    if not used_operator:
        return pd.DataFrame([])
    
    role = role.strip()
    operands = [operand.strip() for operand in role.split(used_operator)]
    for operand in operands:
        if operand not in df.columns:
            return pd.DataFrame([])
        
        if not re.match(r'^[A-Za-z_]+$', operand):
            return pd.DataFrame([])
    

    # Perform the operation
    result_df = df.copy()
    left_operand = operands[0]
    right_operand = operands[1]
    
    if used_operator == '+':
        result_df[new_column] = result_df[left_operand] + result_df[right_operand]
    elif used_operator == '-':
        result_df[new_column] = result_df[left_operand] - result_df[right_operand]    
    elif used_operator == '*':
        result_df[new_column] = result_df[left_operand] * result_df[right_operand]

    return result_df