class Solution:
    def goodNodes(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0

        good_nodes = 1                              # the root, counted up front

        def is_node_good(node, previous_max):
            nonlocal good_nodes
            if node is None:
                return
            if node.val >= previous_max:
                good_nodes += 1
            previous_max = max(previous_max, node.val)
            is_node_good(node.left, previous_max)
            is_node_good(node.right, previous_max)

        is_node_good(root.left, root.val)           # start at the children,
        is_node_good(root.right, root.val)          # with the root's value as the max
        return good_nodes