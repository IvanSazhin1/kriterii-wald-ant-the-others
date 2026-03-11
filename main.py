import logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(message)s")
logger = logging.getLogger(__name__)


demand = [10, 15, 20, 25]
capacity = [10, 15, 20, 25]

idle_cost = 1       # потери от простоя
lost_profit = 2     # недополученная прибыль

logger.info("Программа запущена")
logger.info(f"Возможный спрос: {demand}")
logger.info(f"Стратегии мощности: {capacity}")


# построение матрицы потерь
def build_loss_matrix():
    matrix = []

    for cap in capacity:
        row = []

        for dem in demand:

            if cap > dem:
                loss = (cap - dem) * idle_cost
            elif cap < dem:
                loss = (dem - cap) * lost_profit
            else:
                loss = 0

            row.append(loss)

        matrix.append(row)

    logger.info("Матрица потерь построена")
    return matrix


# критерий Вальда
def wald(matrix):

    max_losses = [max(row) for row in matrix]

    logger.info(f"Максимальные потери по стратегиям: {max_losses}")

    best_index = max_losses.index(min(max_losses))

    logger.info(f"Выбрана стратегия по Вальду: {capacity[best_index]}")

    return capacity[best_index]


# критерий Сэвиджа
def savage(matrix):

    regrets = []

    for j in range(len(demand)):
        column = [matrix[i][j] for i in range(len(capacity))]
        min_value = min(column)

        for i in range(len(capacity)):
            if len(regrets) <= i:
                regrets.append([])

            regrets[i].append(matrix[i][j] - min_value)

    logger.info(f"Матрица сожалений: {regrets}")

    max_regret = [max(row) for row in regrets]

    best_index = max_regret.index(min(max_regret))

    logger.info(f"Выбрана стратегия по Сэвиджу: {capacity[best_index]}")

    return capacity[best_index]


# критерий Гурвица
def hurwicz(matrix, alpha=0.6):

    values = []

    for row in matrix:

        best = min(row)
        worst = max(row)

        value = alpha * best + (1 - alpha) * worst

        values.append(value)

    logger.info(f"Значения критерия Гурвица: {values}")

    best_index = values.index(min(values))

    logger.info(f"Выбрана стратегия по Гурвицу: {capacity[best_index]}")

    return capacity[best_index]

# основной блок
def main():

    matrix = build_loss_matrix()

    logger.info(f"Матрица потерь: {matrix}")

    w = wald(matrix)
    s = savage(matrix)
    h = hurwicz(matrix)

    print("\nМатрица потерь:")
    for row in matrix:
        print(row)

    print("\nРезультаты:")
    print("Критерий Вальда:", w)
    print("Критерий Сэвиджа:", s)
    print("Критерий Гурвица:", h)


if __name__ == "__main__":
    main()