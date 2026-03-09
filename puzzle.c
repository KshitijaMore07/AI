#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>

#define N 3 // 3x3 puzzle
#define MAX_STATES 362880 // 9! possible states

// Structure to represent a puzzle state
typedef struct Node {
    int puzzle[N][N];
    int g; // cost from start
    int h; // heuristic cost to goal
    int f; // total cost
    struct Node *parent;
} Node;

// Goal state
int goal[N][N] = {
    {1, 2, 3},
    {4, 5, 6},
    {7, 8, 0} // 0 represents the blank tile
};

// Moves: up, down, left, right
int moves[4][2] = {
    {-1, 0}, {1, 0}, {0, -1}, {0, 1}
};

// Function to check if two states are equal
int isSame(int a[N][N], int b[N][N]) {
    for (int i = 0; i < N; i++)
        for (int j = 0; j < N; j++)
            if (a[i][j] != b[i][j])
                return 0;
    return 1;
}

// Manhattan distance heuristic
int manhattanDistance(int puzzle[N][N]) {
    int dist = 0;
    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j++) {
            int val = puzzle[i][j];
            if (val != 0) {
                int targetX = (val - 1) / N;
                int targetY = (val - 1) % N;
                dist += abs(i - targetX) + abs(j - targetY);
            }
        }
    }
    return dist;
}

// Function to copy puzzle state
void copyPuzzle(int src[N][N], int dest[N][N]) {
    for (int i = 0; i < N; i++)
        for (int j = 0; j < N; j++)
            dest[i][j] = src[i][j];
}

// Function to print puzzle
void printPuzzle(int puzzle[N][N]) {
    for (int i = 0; i < N; i++) {
        for (int j = 0; j < N; j++) {
            if (puzzle[i][j] == 0)
                printf("  ");
            else
                printf("%d ", puzzle[i][j]);
        }
        printf("\n");
    }
    printf("\n");
}

// Check if puzzle is solvable
int isSolvable(int puzzle[N][N]) {
    int arr[N*N], k = 0;
    for (int i = 0; i < N; i++)
        for (int j = 0; j < N; j++)
            arr[k++] = puzzle[i][j];

    int invCount = 0;
    for (int i = 0; i < N*N - 1; i++) {
        for (int j = i + 1; j < N*N; j++) {
            if (arr[i] && arr[j] && arr[i] > arr[j])
                invCount++;
        }
    }
    return (invCount % 2 == 0);
}

// Priority queue node array
Node *openList[MAX_STATES];
int openCount = 0;

// Closed list to store visited states
Node *closedList[MAX_STATES];
int closedCount = 0;

// Add to open list (priority queue based on f)
void addToOpenList(Node *node) {
    int i = openCount++;
    openList[i] = node;
    // Simple insertion sort for priority queue
    while (i > 0 && openList[i]->f < openList[i-1]->f) {
        Node *temp = openList[i];
        openList[i] = openList[i-1];
        openList[i-1] = temp;
        i--;
    }
}

// Check if state is in closed list
int inClosedList(int puzzle[N][N]) {
    for (int i = 0; i < closedCount; i++) {
        if (isSame(closedList[i]->puzzle, puzzle))
            return 1;
    }
    return 0;
}

// Reconstruct and print path
void printPath(Node *node) {
    if (node == NULL) return;
    printPath(node->parent);
    printPuzzle(node->puzzle);
}

// Solve puzzle using A*
void solvePuzzle(int start[N][N]) {
    if (!isSolvable(start)) {
        printf("This puzzle is unsolvable.\n");
        return;
    }

    Node *startNode = (Node *)malloc(sizeof(Node));
    copyPuzzle(start, startNode->puzzle);
    startNode->g = 0;
    startNode->h = manhattanDistance(start);
    startNode->f = startNode->g + startNode->h;
    startNode->parent = NULL;

    addToOpenList(startNode);

    while (openCount > 0) {
        Node *current = openList[0];
        // Remove from open list
        for (int i = 1; i < openCount; i++)
            openList[i-1] = openList[i];
        openCount--;

        if (isSame(current->puzzle, goal)) {
            printf("Solution found in %d moves:\n", current->g);
            printPath(current);
            return;
        }

        closedList[closedCount++] = current;

        // Find blank tile
        int blankX, blankY;
        for (int i = 0; i < N; i++)
            for (int j = 0; j < N; j++)
                if (current->puzzle[i][j] == 0) {
                    blankX = i;
                    blankY = j;
                }

        // Generate neighbors
        for (int m = 0; m < 4; m++) {
            int newX = blankX + moves[m][0];
            int newY = blankY + moves[m][1];

            if (newX >= 0 && newX < N && newY >= 0 && newY < N) {
                Node *neighbor = (Node *)malloc(sizeof(Node));
                copyPuzzle(current->puzzle, neighbor->puzzle);
                // Swap blank with neighbor
                neighbor->puzzle[blankX][blankY] = neighbor->puzzle[newX][newY];
                neighbor->puzzle[newX][newY] = 0;

                if (inClosedList(neighbor->puzzle)) {
                    free(neighbor);
                    continue;
                }

                neighbor->g = current->g + 1;
                neighbor->h = manhattanDistance(neighbor->puzzle);
                neighbor->f = neighbor->g + neighbor->h;
                neighbor->parent
            