import { Bar, BarChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";

export default function XaiDriversPresenter({ drivers }) {
  const data = (drivers || []).map((item) => ({
    name: item.driver.replace(" & ", " &\n"),
    contribution: item.contribution,
  }));

  return (
    <div className="h-44">
      <ResponsiveContainer width="100%" height="100%">
        <BarChart data={data} layout="vertical" margin={{ top: 0, right: 16, left: 8, bottom: 0 }}>
          <XAxis type="number" domain={[0, 50]} hide />
          <YAxis type="category" dataKey="name" width={150} tick={{ fontSize: 11 }} />
          <Tooltip formatter={(value) => [`${value}%`, "Contribution"]} />
          <Bar dataKey="contribution" fill="#0f766e" radius={[0, 0, 0, 0]} />
        </BarChart>
      </ResponsiveContainer>
    </div>
  );
}
