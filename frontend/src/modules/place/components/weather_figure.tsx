export default function WeatherFigure({ value, unit, label }: { value: string; unit: string; label: string }) {
  return (
    <p>
      <span className="block text-ui-title-sm font-semibold tracking-tight">{value} <span className="text-ui-small tracking-normal">{unit}</span></span>
      <span className="block text-ui-meta text-muted-foreground">{label}</span>
    </p>
  )
}
