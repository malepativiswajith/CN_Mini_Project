Clock Synchronization in Distributed Systems
Overview

This project focuses on clock synchronization in distributed systems. In a network, each system maintains its own clock, which may drift over time due to hardware and environmental differences. This leads to inconsistencies between systems.

The project demonstrates how synchronization can be achieved using:

Cristian's Algorithm
Berkeley Algorithm
Network Time Protocol (NTP)
Objectives
Understand clock drift and synchronization problems
Implement Cristian's Algorithm and Berkeley Algorithm
Study Network Time Protocol (NTP)
Compare accuracy, efficiency, and scalability
Key Concepts
Clock Drift

Clocks in different systems run at slightly different speeds, causing time differences over time.

Synchronization

The process of aligning clocks across multiple systems to maintain a consistent time.

Algorithms Implemented
1. Cristian's Algorithm
A client-server approach
The client requests time from a server
The client adjusts its clock based on the server's time and estimated delay

Advantages:

Simple and easy to implement
Works well with a reliable server

Limitations:

Depends on a single time server
Network delay can affect accuracy
2. Berkeley Algorithm
Does not require an external time server
One node acts as a master
The master collects time from all nodes
Computes the average time
Sends adjustments to all nodes

Advantages:

No need for a highly accurate clock
Suitable for distributed systems

Limitations:

Master node failure affects the system
Communication overhead
3. Network Time Protocol (NTP)
A real-world protocol used for clock synchronization
Uses a hierarchical system (stratum levels)
Adjusts time considering delay and drift

Advantages:

High accuracy
Scalable and widely used
System Design

The system simulates:

Multiple client nodes
A time server (for Cristian's Algorithm)
A master node (for Berkeley Algorithm)
Workflow
Initialize nodes with different local times
Apply synchronization algorithm
Measure time differences before and after synchronization
Comparison

Cristian's Algorithm:

Type: Client-Server
Accuracy: Moderate
Scalability: Low

Berkeley Algorithm:

Type: Distributed
Accuracy: Moderate
Scalability: Medium

NTP:

Type: Hierarchical
Accuracy: High
Scalability: High
How to Run

Compile:

gcc main.c -o sync

Run:

./sync
Results
Clock differences were reduced after synchronization
NTP provided the highest accuracy
Berkeley algorithm worked well without an external clock
Conclusion

Clock synchronization is essential in distributed systems to maintain consistency. Different algorithms provide different trade-offs between simplicity, accuracy, and scalability.

Authors
Talha Nawaz- PES2UG24CS282
Naveen karthikeyan - PES2UG24CS306 
Malepati Viswajith- PES2UG24CS259