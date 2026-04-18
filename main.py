class Metric:
    def __init__(self, name, value):
        self.name = name
        self.value = value

class MonitoringSystem:
    def __init__(self):
        self.metrics = []

    def add_metric(self, metric):
        self.metrics.append(metric)

    def get_metrics(self):
        return self.metrics

    def calculate_average(self):
        sum_values = 0
        for metric in self.metrics:
            sum_values += metric.value
        return sum_values / len(self.metrics)

    def find_max(self):
        max_metric = self.metrics[0]
        for metric in self.metrics:
            if metric.value > max_metric.value:
                max_metric = metric
        return max_metric

    def find_min(self):
        min_metric = self.metrics[0]
        for metric in self.metrics:
            if metric.value < min_metric.value:
                min_metric = metric
        return min_metric

system = MonitoringSystem()
system.add_metric(Metric("CPU", 50))
system.add_metric(Metric("Memory", 30))
system.add_metric(Metric("Disk", 20))
print(system.calculate_average())
print(system.find_max().name)
print(system.find_min().name)
for metric in system.get_metrics():
    print(metric.name, metric.value)