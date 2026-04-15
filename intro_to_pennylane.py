import numpy as np
import pennylane as qml

class PennyLaneIntro:
    def __init__(self):
        pass
    # ---------------- ----------------  Question 1 ---------------- ----------------  
    
    def circuit_1(self, theta:float, phi:float): # 3 points
        """ Generate a circuit based on Question 1.
        """
        ##################
        # YOUR CODE HERE #
        ##################

        # REORDER THESE 5 GATES TO MATCH THE CIRCUIT IN THE PICTURE

        qml.RY(phi, wires=1)
        qml.RX(theta, wires=2)
        qml.CNOT(wires=[0, 1])
        qml.CNOT(wires=[2, 0])
        qml.Hadamard(wires=0)

        # This is the measurement; we return the probabilities of all possible output states
        # You'll learn more about what types of measurements are available in a later node
        return qml.probs(wires=[0, 1, 2])
    
    # ---------------- ----------------  Question 2 ---------------- ----------------  
    
    def create_qnode(self): # 3 points
        """ Return QNode and the output of the QNode """
        
        dev = qml.device("default.qubit", wires=3) 

        ## ADD THE QNODE DECORATOR
        @qml.qnode(dev)
        def circuit_2(theta, phi, omega):  # REMEMBER TO ADD THE INPUT PARAMETERS
            """ Generate a circuit based on Question 2
            """
            ##################
            # YOUR CODE HERE #
            ##################
            # IMPLEMENT THE CIRCUIT DESCRIBED IN THE QUESTION
            qml.RX(theta, wires=0)
            qml.RY(phi, wires=1)
            qml.RY(omega, wires=2)
            qml.CNOT(wires=[0, 1])
            qml.CNOT(wires=[1, 2])
            qml.CNOT(wires=[2, 0])
            
            # Return the measured probabilities for all 3 qubits
            return qml.probs(wires=[0, 1, 2])
        
        # We set up some values for the input parameters
        theta, phi, omega = 0.1, 0.2, 0.3
        return circuit_2, circuit_2(theta, phi, omega)  # CHANGE THIS TO RETURN THE QNODE AND ITS OUTPUT (IN THAT EXACT ORDER)
    
    # ---------------- ----------------  Question 3 ---------------- ----------------  

    def applying_unitaries(self, U): # 3 points
        ## Compute the number of qubits required based on U
        if U is None:
            return None

        U = np.array(U)
        if U.ndim != 2 or U.shape[0] != U.shape[1]:
            return None

        dim = U.shape[0]
        if dim == 0 or (dim & (dim - 1)) != 0:
            return None

        identity = np.eye(dim)
        if not (np.allclose(U @ U.conj().T, identity) and np.allclose(U.conj().T @ U, identity)):
            return None

        n_qubits = int(np.log2(dim))
        dev = qml.device("default.qubit", wires=n_qubits)
        # VERIFY IF U IS A UNITARY MATRIX AND RETURN NONE IF NOT
        
        @qml.qnode(dev)
        def apply_u():
            ##################
            # YOUR CODE HERE #
            ##################
            # USE QubitUnitary TO APPLY U TO THE QUBITS
            qml.QubitUnitary(U, wires=list(range(n_qubits)))

            # Return the state
            return qml.state()
        return apply_u
    # ---------------- ----------------  Question 4 ---------------- ----------------  

    def parameterized_unitary(self):  # 3 points
        dev = qml.device("default.qubit", wires=1)

        @qml.qnode(dev)
        def apply_u_as_rot(phi, theta, omega):

            ##################
            # YOUR CODE HERE #
            ##################

            # APPLY A ROT GATE USING THE PROVIDED INPUT PARAMETERS
            qml.Rot(phi, theta, omega, wires=0)
            
            # RETURN THE QUANTUM STATE VECTOR
            return qml.state()
        return apply_u_as_rot
        

    # ---------------- ----------------  Question 5 ---------------- ----------------  
    
    def classically_controlled(self):  # 3 points
        dev = qml.device("default.qubit", wires=1)

        @qml.qnode(dev)
        def controlled_circuit(b:str):
            """Circuit to apply the X and Z gates based on the 2bit string 'b'

            Args:
                b (str): Bitstring for application
            """
            ##################
            # YOUR CODE HERE #
            ##################
            # Prepare |−⟩ state: X|0⟩ = |1⟩, then H|1⟩ = |−⟩
            qml.PauliX(wires=0)
            qml.Hadamard(wires=0)

            if b[0] == "1":
                qml.PauliX(wires=0)

            if b[1] == "1":
                qml.PauliZ(wires=0)
            
            # RETURN THE QUANTUM STATE VECTOR
            return qml.state()
        return controlled_circuit
        