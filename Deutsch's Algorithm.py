import pennylane as qml
from pennylane import numpy as np

class Deutsch:
    def __init__(self):
        self.qubits = 2
        self.functions = [self.constant_0_function, 
                          self.constant_1_function, 
                          self.identity_function, 
                          self.not_function]
        #######################
        ### YOUR CODE BELOW ###
        #######################

        self.dev = qml.device("lightning.qubit", wires=self.qubits) 
    
    def constant_0_function(self,x:int):
        """ Implement a constant function. The function should return 0 for all inputs.

        Args:
            x (int): Function input. Either 0 or 1.
        """
        ######################
        ### YOUR CODE HERE ###
        ######################
        return 0
    
    def constant_1_function(self,x:int):
        """ Implement a constant function. The function should return 1 for all inputs.
        Args:
            x (int): Function input. Either 0 or 1.
        """
        ######################
        ### YOUR CODE HERE ###
        ######################
        return 1

    def identity_function(self,x:int):
        """ Implement an identity function (or balanced). The function should return the input value.

        Args:
            x (int): Function input. Either 0 or 1.
        """
        ######################
        ### YOUR CODE HERE ###
        ######################
        return x

    def not_function(self,x:int):
        """ Implement a NOT function (or balanced). The function should return the negation of the input value.

        Args:
            x (int): Function input. Either 0 or 1.
        """
        ######################
        ### YOUR CODE HERE ###
        ######################
        return 1 - x
    
    def create_oracle_unitary(self,g)-> qml.QNode:
        """ Create a unitary matrix that implements the oracle for the function g. 
        It takes a state x \\otimes y  -> x \\otimes (y XOR g(x)).

        Args:
            g (function): The function being tested. It should be of hte 
        """
        assert g in  self.functions, "Function not in the list of functions"
        ######################
        ### YOUR CODE HERE ###
        ######################
        U_gen = np.zeros((4, 4)) # Create a matrix of zeroes with the shape of the desired unitary
        idx= 0
        for x in range(2):
            for y in range(2):
                val = y ^ g(x) # Compute the XOR of Y and g(x)
                ## Remember as our final state is x \otimes val, we have to convert val to the row correct index for col idx
                row_idx = x * 2 + val
                # Set the value of the unitary matrix at (val,idx) to 1
                U_gen[row_idx, idx] = 1
                
                idx+=1 # Do not modify this line
                
        return U_gen # Return the unitary matrix
    
    def deutsch_circuit(self,U:np.array) -> qml.QNode :
        """ Create the Deutsch circuit using the unitary U.

        Args:
            U (np.array): Unitary that implements the function to be tested

        Returns:
            qml.QNode: The quantum circuit for Deutsch's algorithm given a unitary U
        """

        # Create a Qnode decorator with the device
        @qml.qnode(self.dev)
        def circuit():
            # Apply the appropriate gates to create the Deutsch circuit
            qml.Hadamard(wires=0)
            qml.PauliX(wires=1)
            qml.Hadamard(wires=1)
            
            qml.QubitUnitary(U, wires=[0, 1])
            
            qml.Hadamard(wires=0)

            # Measure the first qubit
            return qml.expval(qml.PauliZ(0))
        return circuit
    
    def run(self):
        """Run the Deutsch algorithm for all functions and return the results"""
        # raise NotImplementedError # Remove this line when you implement the function
        results = {}
        for f in self.functions:
            ######################
            ### YOUR CODE HERE ###
            ######################
            U = self.create_oracle_unitary(f) 
            circuit = self.deutsch_circuit(U)
            expval = circuit()
            result = int(0 if expval > 0 else 1)
            ###########################
            ### Do not Modify Below ###
            ###########################
            if result == 0:
                out = "Constant Function"
            else:
                out = "Balanced Function"
            
            results[f.__name__] = out
        return results