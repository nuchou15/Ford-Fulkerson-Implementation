## Implementation of Ford-Fulkerson Algorithm which basically finds ...

# Depth-first search to find an augmenting path. bfs would be Edmond-Karps implementation. 
def dfs(residual, current, sink, visited, parent):

    visited[current] = True # current vertex -> visited 

    # Loop to look at every possible neighboring vertex
    for neighbor in range(len(residual)):
        # If there is remaining capacity and we haven't visited the neighbor yet
        if residual[current][neighbor] > 0 and not visited[neighbor]:
            # Then remember where we came from
            parent[neighbor] = current
            # If we reached the sink, the we found a path!
            if neighbor == sink:
                return True
            # Else, continue searching from this neighbor
            if dfs(residual, neighbor, sink, visited, parent):
                return True
    # Else, no path was found
    return False


# Next we will implement that actual Ford-Fulkerson Algorithm
def ford_fulkerson(graph, source, sink):

    n = len(graph) # get the # of vertices
    residual = [] # make a copy of the graph which we will modify instead of the OG
 
    for i in range(n):
        residual.append(graph[i].copy())

    max_flow = 0 # keep track of the total flow

    # Keep searching for paths until none can be found 
    while True:
        # no vertices have been visited initially
        visited = [False] * n
        # remember the prev. vertex 
        parent = [-1] * n

        # Find a path from source to sink using our DFS impelmentation
        if not dfs(residual, source, sink, visited, parent):
            break

        # We will now find the bottle neck capacity of the path
        path_flow = float("inf")

        # we will start at sink and work backwards
        current = sink

        # finding bottleneck capacity
        while current != source:

            # find prev. vertex
            previous = parent[current]

            # find the smallest remaining capacity
            path_flow = min(path_flow, residual[previous][current])
            # move backward
            current = previous

        current = sink # update residual graph

        # update residual graph
        while current != source:

            # find prev vertex
            previous = parent[current]
            # subtract flow from forward edge
            residual[previous][current] -= path_flow
            # add capacity to bakward edge
            residual[current][previous] += path_flow

            # Move backward
            current = previous
        # add this path's flow to the total flow 
        max_flow += path_flow

    # return both max flow and residual graph
    return max_flow, residual


# Kidney Matching example implementaiton 
def kidney_matching(compatibility):

    num_donors = len(compatibility) # number of donors
    num_recipients = len(compatibility[0]) # number of recipients
    source = 0 # source vertex
    donor_start = 1 # donors will start at index of 1
    recipient_start = donor_start + num_donors # recipients come after all donors
    sink = recipient_start + num_recipients #finally, the sink comes after all recipients
    total_vertices = sink + 1 # total number of vertices 

    graph = [] # empty adjaceny matrix

    # create adjanceny matrix of zeros
    for i in range(total_vertices):
        graph.append([0] * total_vertices)

    # connect the source to every donor
    for donor in range(num_donors):
        # every donor can donate at most one kidney
        graph[source][donor_start + donor] = 1

    # connect donors to compatible recipients
    for donor in range(num_donors):
        for recipient in range(num_recipients):
            # check if this donor is compatible with this recipient
            if compatibility[donor][recipient] == 1:
                # add an edge with capacity 1
                graph[donor_start + donor][recipient_start + recipient] = 1

    # connect every recipient to the sink
    for recipient in range(num_recipients):
        # every recipient can receive at most one kidney
        graph[recipient_start + recipient][sink] = 1

    # now we will run the Ford-Fulkerson algo on our newly created network
    max_matches, residual = ford_fulkerson(graph, source, sink)

    # We will now find the final matches.

    # store the donor-recipient pairs
    matches = []

    # Check every possible donor-recipient combination
    for donor in range(num_donors):
        for recipient in range(num_recipients):
            # get corresponding vertex numbers
            donor_vertex = donor_start + donor
            recipient_vertex = recipient_start + recipient

            # If the original edge had capacity of 1 but now
            # has capacity of 0, one unit of flow uses this edge
            if (compatibility[donor][recipient] == 1 and
                    residual[donor_vertex][recipient_vertex] == 0):
                # store the donor and recipient numbers
                matches.append((donor + 1, recipient + 1))
    # return the number of matches and the actual pairs
    return max_matches, matches

# Test our kidney matching. Each row represents a donor and each column represents a recipient
# 1 = compatible, 0= not compatible
compatibility = [
    [1, 1, 0],  # ex. donor 1 can donate to recipients 1 and 2
    [1, 0, 0],  
    [0, 1, 1] 
]

# run the kidney matching algorithm
max_matches, matches = kidney_matching(compatibility)

# print the results
print("Max. number of matches:", max_matches)

print("Donor-recipient pairs:")

for donor, recipient in matches:
    print("Donor", donor, "-> Recipient", recipient)

# We should get donor 1 -> recipeint 2, donor 2 -> recipient 1, donor 3 -> recipient 3.