from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit.circuit import ForLoopOp
import matplotlib.pyplot as plt
# define a block on custom registers
block_qreg = QuantumRegister(1, "qb")
block_creg = ClassicalRegister(1, "cb")
block = QuantumCircuit(block_qreg, block_creg)
block.measure(block_qreg, block_creg)
block.draw("mpl")  # check drawing works
plt.show()
# # put the measure in a for loop
# for_loop = ForLoopOp([0, 1, 2], None, block)

# # append to a circuit and check drawing works
# qreg = QuantumRegister(1, "qc")
# creg = ClassicalRegister(1, "cc")
# circuit = QuantumCircuit(qreg, creg)
# circuit.append(for_loop, qreg, creg)

# # attempt to draw
# # try:
# print(circuit.draw())
# # except Exception as exc:
#     # print("Text draw failed!")
#     # print(exc)

# # or to plot
# # try:
# circuit.draw("mpl")
# # except Exception as exc:
# #     print("MPL failed!")
# #     print(exc)